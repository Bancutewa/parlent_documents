# Load env
from dotenv import load_dotenv
load_dotenv()

import parlant.sdk as p
import asyncio

from datetime import datetime


@p.tool
async def get_insurance_providers(context: p.ToolContext) -> p.ToolResult:
    return p.ToolResult(["Mega Insurance", "Acme Insurance"])

@p.tool
async def get_phone_number(context: p.ToolContext) -> p.ToolResult:
    return p.ToolResult("+1-234-567-8900")

@p.tool
async def get_upcoming_slots(context: p.ToolContext) -> p.ToolResult:
    # Giả lập lấy thời gian rảnh từ database
    return p.ToolResult(data=["Thứ Hai 10 AM", "Thứ Ba 2 PM", "Thứ Tư 1 PM"])

@p.tool
async def get_later_slots(context: p.ToolContext) -> p.ToolResult:
    # Giả lập lấy thời gian rảnh xa hơn
    return p.ToolResult(data=["3/11, 11:30 AM", "12/11, 3 PM"])

@p.tool
async def schedule_appointment(context: p.ToolContext, datetime: datetime) -> p.ToolResult:
    # Giả lập đặt lịch hẹn
    return p.ToolResult(data=f"Đã đặt lịch hẹn vào lúc {datetime}")

@p.tool
async def get_lab_results(context: p.ToolContext) -> p.ToolResult:
    # Simulate fetching lab results from a database or API,
    # using the customer ID from the context.
    lab_results = {
        "report": "Các xét nghiệm đều trong phạm vi hợp lệ",
        "prognosis": "Bệnh nhân hoàn toàn ổn!",
    }

    return p.ToolResult(
        data={
            "report": lab_results["report"],
            "prognosis": lab_results["prognosis"],
        }
    )

async def add_domain_glossary(agent: p.Agent) -> None:
    # Thêm các thuật ngữ chuyên ngành hoặc thông tin cố định
    await agent.create_term(
        name="Office Phone Number",
        description="Số điện thoại văn phòng là +1-234-567-8900",
    )
    await agent.create_term(
        name="Office Hours",
        description="Giờ làm việc từ Thứ Hai đến Thứ Sáu, 9 giờ sáng đến 5 giờ chiều",
    )
    await agent.create_term(
        name="Charles Xavier",
        synonyms=["Professor X"],
        description="Bác sĩ nổi tiếng chuyên về thần kinh học",
    )

async def create_scheduling_journey(server: p.Server, agent: p.Agent) -> p.Journey:
    # Tạo hành trình đặt lịch khám
    journey = await agent.create_journey(
        title="Đặt lịch hẹn khám bệnh",
        description="Hỗ trợ bệnh nhân chọn thời gian phù hợp để đặt lịch hẹn với bác sĩ.",
        conditions=["Bệnh nhân muốn đặt lịch khám", "Người dùng nói muốn đặt lịch", "Bệnh nhân cần lịch hẹn"],
    )

    # Bước 1: Xác định lý do khám bệnh
    t0 = await journey.initial_state.transition_to(
        chat_state="Hỏi bệnh nhân lý do đến khám (ví dụ: khám định kỳ, đau họng, kiểm tra sức khỏe...)"
    )

    # Bước 2: Lấy danh sách lịch trống sắp tới và đưa vào context
    t1 = await t0.target.transition_to(tool_state=get_upcoming_slots)

    # Bước 3: Liệt kê các khung giờ trống và hỏi bệnh nhân khung nào phù hợp
    t2 = await t1.target.transition_to(
        chat_state="Liệt kê các khung giờ trống trong tuần này và hỏi: “Anh/chị thấy khung giờ nào trong số này phù hợp ạ?”"
    )

    # Nhánh chính (happy path): Bệnh nhân chọn được 1 khung giờ
    t3 = await t2.target.transition_to(
        chat_state="Xác nhận lại thông tin với bệnh nhân trước khi đặt: ngày giờ, họ tên, số điện thoại, lý do khám...",
        condition="Bệnh nhân chọn một khung giờ cụ thể",
    )

    t4 = await t3.target.transition_to(
        tool_state=schedule_appointment,
        condition="Bệnh nhân xác nhận thông tin chính xác",
    )
    t5 = await t4.target.transition_to(
        chat_state="Thông báo đặt lịch thành công, gửi xác nhận qua tin nhắn/SMS và nhắc bệnh nhân đến đúng giờ"
    )
    await t5.target.transition_to(state=p.END_JOURNEY)

    # Nhánh 1: Không khung giờ nào trong tuần này phù hợp → hỏi lịch tuần sau
    t6 = await t2.target.transition_to(
        tool_state=get_later_slots,
        condition="Bệnh nhân trả lời không khung giờ nào phù hợp, không có thời gian, bận hết",
    )
    t7 = await t6.target.transition_to(
        chat_state="Liệt kê các khung giờ trống tuần sau và hỏi: “Tuần sau anh/chị có thể sắp xếp được khung giờ nào trong số này không ạ?”"
    )

    # Nếu tuần sau chọn được → quay lại nhánh xác nhận (happy path)
    await t7.target.transition_to(
        state=t3.target,
        condition="Bệnh nhân chọn một khung giờ tuần sau"
    )

    # Nhánh cuối: Cả 2 tuần đều không được → hướng dẫn gọi trực tiếp phòng khám
    t8 = await t7.target.transition_to(
        chat_state="Xin lỗi vì chưa sắp xếp được lịch online. Vui lòng gọi trực tiếp hotline 0123 456 789 "
                 "hoặc đến quầy lễ tân để được hỗ trợ đặt lịch linh hoạt hơn ạ. Cảm ơn anh/chị!",
        condition="Bệnh nhân vẫn không chọn được khung giờ nào, vẫn bận, không có thời gian"
    )
    await t8.target.transition_to(state=p.END_JOURNEY)

    return journey

async def create_lab_results_journey(server: p.Server, agent: p.Agent) -> p.Journey:
  # Create the journey
  journey = await agent.create_journey(
    title="Kết quả xét nghiệm",
    description="Lấy kết quả xét nghiệm và giải thích cho bệnh nhân.",
    conditions=["Bệnh nhân muốn xem kết quả xét nghiệm"],
  )

  t0 = await journey.initial_state.transition_to(tool_state=get_lab_results)

  await t0.target.transition_to(
    chat_state="Bệnh nhân không tìm thấy kết quả xét nghiệm",
    condition="Kết quả xét nghiệm không tìm thấy",
  )

  await t0.target.transition_to(
    chat_state="Giải thích kết quả xét nghiệm cho bệnh nhân - kết quả bình thường",
    condition="Kết quả xét nghiệm bình thường",
  )

  await t0.target.transition_to(
    chat_state="Giải thích kết quả xét nghiệm cho bệnh nhân - kết quả không bình thường",
    condition="Kết quả xét nghiệm không bình thường",
  )

  # Handle edge cases with guidelines...

  await agent.create_guideline(
    condition="Bệnh nhân nhấn bạn để có thêm kết luận về kết quả xét nghiệm",
    action="Bệnh nhân nhấn bạn để có thêm kết luận về kết quả xét nghiệm"
  )

  return journey
async def main() -> None:
    async with p.Server() as server:
        agent = await server.create_agent(
            name="Healthcare Agent",
            description="Tỏ ra đồng cảm và trấn an bệnh nhân."
        )
        await add_domain_glossary(agent)
        scheduling_journey = await create_scheduling_journey(server, agent)
        lab_results_journey = await create_lab_results_journey(server, agent)

        # Tạo một tình huống mơ hồ
        status_inquiry = await agent.create_observation(
            "Bệnh nhân yêu cầu theo dõi lần khám, nhưng không rõ theo cách nào",
        )

        # Yêu cầu agent làm rõ giữa 2 hành trình
        await status_inquiry.disambiguate([scheduling_journey, lab_results_journey])  

        await agent.create_guideline(
            condition="Bệnh nhân hỏi về bảo hiểm",
            action="Liệt kê các bên bảo hiểm chấp nhận và bảo họ gọi văn phòng để biết chi tiết",
            tools=[get_insurance_providers]
        )

        await agent.create_guideline(
            condition="Bệnh nhân hỏi về số điện thoại",
            action="Liệt kê số điện thoại của bệnh viện",
            tools=[get_phone_number]
        )

        await agent.create_guideline(
            condition="Bệnh nhân hỏi chuyện không liên quan đến y tế",
            action="Lịch sự từ chối và không tham gia vào yêu cầu đó.",
        )  

if __name__ == "__main__":
    asyncio.run(main())