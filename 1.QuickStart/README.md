# 1. Installation

## 1.1 Parlant là gì?

Parlant là một Alignment Engine mã nguồn mở dành riêng cho các AI agent trò chuyện (conversational LLM agents).

Nó giúp bạn tạo ra những agent khách hàng (customer-facing) vừa thông minh, vừa tuân thủ chính xác yêu cầu kinh doanh, không bị hallucinate (tự bịa chuyện), và bạn luôn biết chính xác tại sao agent lại trả lời như vậy.

Nó cung cấp cho bạn tất cả cấu trúc cần thiết để xây dựng các AI agent hành xử chính xác theo yêu cầu doanh nghiệp của bạn:

- Journeys (Hành trình): Xác định rõ ràng hành trình khách hàng và cách agent của bạn nên phản hồi ở từng bước.
- Behavioral Guidelines (Hướng dẫn Hành vi): Dễ dàng tạo dựng hành vi cho agent; Parlant sẽ khớp các yếu tố liên quan theo ngữ cảnh.
- Tool Use (Sử dụng Công cụ): Gắn các API bên ngoài, trình thu thập dữ liệu (data fetchers), hoặc các dịch vụ backend vào các sự kiện tương tác cụ thể.
- Domain Adaptation (Thích ứng Miền): Dạy cho agent của bạn các thuật ngữ chuyên ngành và tạo ra các phản hồi được cá nhân hóa.
- Canned Responses (Phản hồi Mẫu): Sử dụng các mẫu phản hồi để loại bỏ ảo giác (hallucinations) và đảm bảo tính nhất quán về phong cách.
- Explainability (Khả năng Giải thích): Hiểu lý do tại sao và khi nào mỗi hướng dẫn (guideline) được khớp và tuân theo.

## 1.2 Cài đặt Parlant

```
pip install parlant
```

Yêu cầu: Python 3.10 trở lên.
Nếu muốn thử các tính năng mới nhất (phiên bản develop):

```
pip install git+https://github.com/emcie-co/parlant@develop
```

## 1.3 Tạo Agent đầu tiên (ví dụ cơ bản)

Tạo file main.py:

```python
from dotenv import load_dotenv
load_dotenv()

import asyncio
import parlant.sdk as p
async def main():
    # Configure the server to use Gemini
    async with p.Server(nlp_service=p.NLPServices.gemini) as server:
        agent = await server.create_agent(
            name="Otto Carmen",
            description="Bạn làm việc tại một đại lý ô tô"
        )

        # Verify agent creation
        print(f"Agent {agent.name} created successfully with Gemini service.")

asyncio.run(main())
```

Bạn sẽ nhận thấy Parlant tuân theo mô hình lập trình bất đồng bộ (asynchronous) với async và await. Đây là một tính năng mạnh mẽ của Python cho phép bạn viết mã xử lý nhiều tác vụ cùng lúc, giúp agent của bạn xử lý nhiều yêu cầu đồng thời hơn trong môi trường production.

Parlant sử dụng OpenAI làm nhà cung cấp NLP mặc định, vì vậy bạn cần đảm bảo đã thiết lập OPENAI_API_KEY trong môi trường của mình.

Nhưng trong ví dụ hiện tại sử dụng Gemini, vì vậy bạn cần đảm bảo đã thiết lập GEMINI_API_KEY trong môi trường của mình.

Parlant hỗ trợ nhiều nhà cung cấp LLM theo mặc định, có thể truy cập thông qua lớp p.NLPServices. Bạn cũng có thể thêm nhà cung cấp của riêng mình bằng cách triển khai giao diện p.NLPService.

Để sử dụng một trong các nhà cung cấp tích hợp sẵn, bạn có thể chỉ định nó khi tạo server. Ví dụ:

```python
async with p.Server(nlp_service=p.NLPServices.gemini) as server:
    agent = await server.create_agent(
        name="Otto Carmen",
        description="Bạn làm việc tại một đại lý ô tô"
    )
```

Lưu ý rằng bạn có thể cần cài đặt thêm gói "extra" cho một số nhà cung cấp. Ví dụ, để sử dụng dịch vụ NLP của Gemini, bạn cần cài đặt gói "gemini":

```bash
pip install parlant[gemini]
```

Khuyến nghị của đội ngũ Parlant: dùng OpenAI GPT-4o / GPT-4o-mini hoặc Cerebras Llama3.1-70B – 2 model này cho output JSON cực kỳ ổn định và ít hallucinate nhất.

## 1.4 Kiểm thử Agent của bạn

Để kiểm tra cài đặt của bạn, hãy truy cập http://localhost:8800 và bắt đầu một phiên mới với agent.

<img src="images/post-installation-demo.gif" alt="post-installation-demo">

## 1.5 Tạo Guideline đầu tiên (linh hồn của Parlant)

Guidelines là cốt lõi của mô hình căn chỉnh (alignment model) của Parlant. Chúng cho phép bạn xác định cách agent nên phản hồi với các đầu vào hoặc điều kiện cụ thể của người dùng. Parlant quản lý ngữ cảnh guideline một cách thông minh cho bạn, vì vậy bạn có thể thêm bao nhiêu guideline tùy thích mà không lo bị quá tải ngữ cảnh (context overload) hay các vấn đề quy mô khác.

```python
import asyncio
import parlant.sdk as p

async def main():
    async with p.Server(nlp_service=p.NLPServices.gemini) as server:
        agent = await server.create_agent(
            name="Otto Carmen",
            description="Bạn làm việc tại một đại lý ô tô"
        )

        # Thêm guideline đầu tiên
        await agent.create_guideline(
            condition="khách hàng chào hỏi",                  # Khi nào kích hoạt
            action="chào lại và mời khách uống nước mát"      # Agent phải làm gì
        )

asyncio.run(main())
```

Chạy lại

```
python main.py
```

Refresh trang web → mở lại session mới → gõ “Xin chào” hoặc “Chào anh” → bạn sẽ thấy agent tự động mời nước ngay lập tức!

Bạn có thể thêm hàng trăm, hàng nghìn guideline như vậy mà không lo bị quá tải context – Parlant tự động quản lý context rất thông minh.
<img src="images/demo_guildline.png" alt="demo_guildline">

## 1.6 Dùng Widget React chính thức (nhanh nhất cho frontend)

Nếu dự án frontend của bạn dùng React:

```
npm install parlant-chat-react
```

Code mẫu App.jsx:

```jsx
import React from "react";
import ParlantChatbox from "parlant-chat-react";

function App() {
  return (
    <div>
      <h1>Đại lý ô tô XYZ</h1>
      <ParlantChatbox
        server="http://127.0.0.1:8000" // URL server Parlant của bạn
        agentId="Otto Carmen" // Tên agent chính xác
      />
    </div>
  );
}

export default App;
```

Siêu nhanh, chỉ 5 phút là có giao diện chat đẹp chạy được.

Để biết thêm tài liệu và tùy chỉnh, hãy xem repo GitHub: https://github.com/emcie-co/parlant-chat-react.

```
npm install parlant-chat-react
```

## 1.7 Cài đặt Client SDK(s)

Để tạo một ứng dụng frontend tùy chỉnh tương tác với server Parlant, chúng tôi khuyên bạn nên cài đặt các client SDK native của chúng tôi. Hiện tại chúng tôi hỗ trợ Python và TypeScript (cũng hoạt động với JavaScript).

```
pip install parlant-client
```

Bạn có thể xem hướng dẫn của chúng tôi về việc tích hợp frontend tùy chỉnh tại đây: <a href="https://www.parlant.io/docs/production/custom-frontend/">Custom Frontend Integration.</a>.

# 2. Động Lực & Lý Do Nên Dùng Parlant

## 2.1 Vấn đề thực tế khi làm AI agent khách hàng

- Agent hay nói linh tinh, lạc đề, hallucinate.
- Prompt càng ngày càng dài và rối.
- Dùng flowchart thì cứng nhắc, khách khó chịu.
- Dùng ReAct/graph thì không kiểm soát được hành vi nhất quán.

## 2.2 Parlant giải quyết bằng gì? → Alignment Modeling

Thay vì nhồi hết vào prompt, Parlant dùng hàng trăm/nghìn **Guideline** nhỏ, rõ ràng:

```python
await agent.create_guideline(
    condition="khách hàng hỏi giá xe",
    action="luôn trả lời theo bảng giá chính thức, không giảm giá lung tung"
)
```

→ Parlant tự động:

- Hiểu khi nào guideline này liên quan
- Chỉ đưa vào context những guideline cần thiết
- Ép model tuân thủ (enforcement)
- Giải thích rõ vì sao nó chọn guideline nào (explainability)

## 2.3 So sánh nhanh

| Cách làm                   | Linh hoạt | Kiểm soát được | Dễ bảo trì | Phù hợp production |
| -------------------------- | --------- | -------------- | ---------- | ------------------ |
| Flowchart cứng             | Thấp      | Cao            | Trung bình | Không              |
| Prompt tự do / ReAct       | Cao       | Thấp           | Khó        | Không              |
| Parlant (Alignment Engine) | Cao       | Rất cao        | Dễ         | Rất tốt            |

## 2.4 Lợi ích lớn nhất của Parlant

1. Agent không bao giờ “tự bịa” nếu bạn không cho phép
2. Thêm 1 dòng guideline = sửa ngay 1 lỗi hành vi
3. Có thể thêm hàng nghìn guideline mà context vẫn nhẹ
4. Luôn biết chính xác tại sao agent trả lời như vậy (có log giải thích)
5. Dễ bàn giao cho team business, không cần biết code cũng thêm được guideline

## 2.5 Tóm lại 1 câu

> Parlant biến việc “dạy” AI agent từ nghệ thuật (prompt engineering) thành kỹ thuật (viết hàng loạt guideline rõ ràng, có kiểm soát 100%).

# 3. Healthcare Agent Example

"Healthcare Agent Example" là một ví dụ sẽ hướng dẫn bạn từng bước sử dụng Parlant để thiết kế và xây dựng một agent y tế với hai hành trình (journeys) khách hàng chính:

1. Đặt lịch hẹn: Agent giúp bệnh nhân tìm thời gian phù hợp để khám bệnh.
2. Kết quả xét nghiệm: Agent lấy kết quả xét nghiệm của bệnh nhân và giải thích chúng.

Bạn sẽ học được cách:

- Trang bị cho agent kiến thức cơ bản về lĩnh vực (domain knowledge).
- Định nghĩa các hành trình với các trạng thái (states) và chuyển đổi (transitions).
- Sử dụng hướng dẫn (guidelines) để kiểm soát hành vi của agent trong các tình huống khó đỡ (edge cases).
- Sử dụng công cụ (tools) để kết nối agent với các hành động và dữ liệu thực tế.
- Làm rõ (disambiguate) các yêu cầu mơ hồ của người dùng.

> Lưu ý: Xây dựng các AI agent phức tạp và đáng tin cậy là một nhiệm vụ khó khăn. Đừng để những lời quảng cáo thổi phồng đánh lừa bạn. Nó không chỉ là việc có framework phù hợp. Khi tự động hóa hội thoại, chúng ta đang tự động hóa ngữ nghĩa phức tạp của giao tiếp con người. Điều này có nghĩa là chúng ta cần thiết kế các hướng dẫn và mô hình hành vi một cách cẩn thận.

## 3.1 Chuẩn bị Môi trường

Trước khi bắt đầu, hãy chắc chắn rằng bạn đã:

- Cài đặt Parlant và thiết lập môi trường Python.
- Chọn nhà cung cấp NLP (như OpenAI, Gemini...) và kết nối nó với server của bạn.

Chúng ta sẽ triển khai agent theo các bước sau:

1. Tạo chương trình cơ bản với mô tả agent đơn giản.
2. Thêm hành trình đặt lịch hẹn, với các trạng thái, chuyển đổi và công cụ.
3. Thêm hành trình kết quả xét nghiệm theo cách tương tự.

## 3.2 Bắt đầu

Chúng ta sẽ viết toàn bộ chương trình trong một file healthcare.py.

```python
# healthcare.py
import parlant.sdk as p
import asyncio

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

async def main() -> None:
    async with p.Server(nlp_service=p.NLPServices.gemini) as server:
        agent = await server.create_agent(
            name="Healthcare Agent",
            description="Tỏ ra đồng cảm và trấn an bệnh nhân.",
        )
        await add_domain_glossary(agent)

if __name__ == "__main__":
    asyncio.run(main())
```

Hiện tại đang chạy bằng GEMINI_API_KEY

Nếu bạn bị lỗi

```
 '"D:\\1.University\\Nam4_2025\\DANTN\\.venv\\Lib\\site-packages\\google\\genai\\errors.py", '
 'line 210, in raise_error_async\n'
 '    raise ClientError(status_code, response_json, response)\n',
 "google.genai.errors.ClientError: 404 NOT_FOUND. {'error': {'code': 404, "
 "'message': 'models/gemini-1.5-flash is not found for API version v1beta, or "
 'is not supported for countTokens. Call ListModels to see the list of '
 "available models and their supported methods.', 'status': 'NOT_FOUND'}}\n"]
```

Dịch

```
"Mô hình models/gemini-1.5-flash không được tìm thấy đối với phiên bản API v1beta, hoặc mô hình này không hỗ trợ phương thức countTokens (đếm token). Hãy gọi ListModels để xem danh sách các mô hình khả dụng và các phương thức được hỗ trợ của chúng."
```

Lý do là model gemini-1.5-flash đã được fix cứng ở file

venv\Lib\site-packages\parlant\adapters\nlp\gemini_service.py

```python
class GoogleEstimatingTokenizer(EstimatingTokenizer):
    def __init__(self, client: google.genai.Client, model_name: str) -> None:
        self._client = client
        self._model_name = model_name

    @override
    async def estimate_token_count(self, prompt: str) -> int:
        model_approximation = {
            "text-embedding-004": "gemini-1.5-flash",
        }.get(self._model_name, self._model_name)

        result = await self._client.aio.models.count_tokens(
            model=model_approximation,
            contents=prompt,
        )

        return int(result.total_tokens or 0)
```

Giải thích: Bạn đang cố gắng sử dụng model tên là gemini-1.5-flash, nhưng thư viện google-genai (đang chạy ở phiên bản v1beta) không tìm thấy nó hoặc model này chưa hỗ trợ tính năng đếm token mà Parlant đang gọi.

Cách khắc phục: vào file venv\Lib\site-packages\parlant\adapters\nlp\gemini_service.py sửa lại thành model gemini-2.5-flash

> Lưu ý: Lỗi này có thể fix ở phiên bản sau của Parlant, cách này chỉ là khắc phục tạm thời

## 3.3 Tạo Hành trình Đặt lịch hẹn (Scheduling Journey)

1. Thêm công cụ (Tools)

Đầu tiên, thêm các công cụ cần thiết để hỗ trợ hành trình này (ví dụ: lấy danh sách giờ trống, đặt lịch).

```python
from datetime import datetime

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
```

2. Xây dựng hành trình

Bây giờ chúng ta sẽ tạo hành trình theo sơ đồ sau

<img src="images/journey_healthcare_flow.png" alt="journey_healthcare_flow">

Chúng ta sẽ tạo một hàm create_scheduling_journey để định nghĩa luồng đi của cuộc hội thoại.

```python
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

    # Thêm vào cuối hàm create_scheduling_journey
    # Xử lý Tình huống Khó (Edge Cases)
    # Bệnh nhân không phải lúc nào cũng nói theo kịch bản. Họ có thể hỏi câu hỏi lạ hoặc có yêu cầu bất ngờ. Parlant xử lý việc này bằng Guidelines (Hướng dẫn).
    await journey.create_guideline(
        condition="Bệnh nhân nói rằng việc khám bệnh là khẩn cấp",
        action="Bảo họ gọi điện cho văn phòng ngay lập tức",
    )

    await t8.target.transition_to(state=p.END_JOURNEY)

    return journey
```

Sau đó gọi hàm này ở hàm main để thêm hành trình vào cho Agent

```python
async def main() -> None:
    async with p.Server(nlp_service=p.NLPServices.gemini) as server:
        agent = await server.create_agent(
            name="Healthcare Agent",
            description="Tỏ ra đồng cảm và trấn an bệnh nhân."
        )

        scheduling_journey = await create_scheduling_journey(server, agent)
```

3. Xử lý Tình huống Khó (Edge Cases)
   Bệnh nhân không phải lúc nào cũng nói theo kịch bản. Họ có thể hỏi câu hỏi lạ hoặc có yêu cầu bất ngờ. Parlant xử lý việc này bằng Guidelines (Hướng dẫn).

```python
async def create_scheduling_journey(server: p.Server, agent: p.Agent) -> p.Journey:
  # ... continued

  # <<Add this to the end of the create_scheduling_journey function>>

  await journey.create_guideline(
    condition="Bệnh nhân nói rằng việc khám bệnh là khẩn cấp",
    action="Bảo họ gọi điện cho văn phòng ngay lập tức",
  )

  # Add more edge case guidelines as needed...

  return journey
```

4. Chạy dự án

Khi bạn chạy chương trình, điều đầu tiên bạn sẽ thấy là Parlant đang đánh giá các thuộc tính ngữ nghĩa (semantic properties) của cấu hình mà bạn đã thiết lập.
Việc này được thực hiện nhằm tối ưu hóa cách mà các hướng dẫn (guidelines) và hành trình (journeys) của bạn được truy xuất, xử lý và tuân theo một cách hiệu quả nhất ở phía hậu trường (behind the scenes).

<img src="images/example-evaluation.gif" alt="example-evaluation">

Khi mà server đã chạy xong, mở trình duyệt và truy cập vào http://localhost:8800

<img src="images/example-scheduling-journey.gif" alt="example-scheduling-journey">

5. Xử Lý Các Yêu Cầu Không Được Hỗ Trợ

- Lúc này bạn có thể nhận thấy agent của mình rất “nhiệt tình” trả lời mọi câu hỏi của khách hàng/bệnh nhân, kể cả khi nội dung đó hoàn toàn vượt quá giới hạn kiến thức và khả năng của nó.
- Đây là hành vi bình thường của các mô hình ngôn ngữ lớn (LLM), nhưng trong rất nhiều trường hợp thực tế, điều này hoàn toàn không thể chấp nhận được.
- Parlant cung cấp nhiều cách có cấu trúc và chặt chẽ để bạn kiểm soát tuyệt đối hành vi (và cả những hành vi sai lệch) của agent.
- Ví dụ hiện tại chỉ là bước khởi đầu; bạn cứ yên tâm, khi tìm hiểu sâu hơn về Parlant, bạn sẽ có thể triển khai một agent thực sự đáng tin cậy và luôn hoạt động đúng trong phạm vi đã định.

## 3.4 Tạo Hành trình Kết quả Xét nghiệm (Lab Results Journey)

Tương tự như trên, chúng ta tạo công cụ lấy kết quả và xây dựng hành trình giải thích kết quả đó.

```python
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
```

Building the Journey

```python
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
```

Cuối cùng, thêm nó vào main function để thêm journey vào agent:

```python
async def main() -> None:
    async with p.Server(nlp_service=p.NLPServices.gemini) as server:
        agent = await server.create_agent(
            name="Healthcare Agent",
            description="Tỏ ra đồng cảm và trấn an bệnh nhân."
        )

        scheduling_journey = await create_scheduling_journey(server, agent)
        lab_results_journey = await create_lab_results_journey(server, agent)
```

Khởi động lại chương trình, mở trình duyệt và truy cập http://localhost:8800 để tương tác với agent của bạn. Hãy thử nói câu gì đó như "Kết quả xét nghiệm của tôi đã có chưa?" hoặc "Tôi muốn đặt lịch hẹn".

<img src="images/Lab Results Journey.png" alt="Lab Results Journey">

## 3.5 Làm rõ Ý định (Disambiguation)

Đôi khi bệnh nhân nói mơ hồ, ví dụ "Tôi muốn theo dõi lần khám trước". Agent cần biết họ muốn đặt lịch tái khám hay xem kết quả.

```python
async def main() -> None:
  async with p.Server() as server:
    agent = await server.create_agent(
        name="Healthcare Agent",
        description="Tỏ ra đồng cảm và trấn an bệnh nhân."
    )

    scheduling_journey = await create_scheduling_journey(server, agent)
    lab_results_journey = await create_lab_results_journey(server, agent)


    # Tạo một tình huống mơ hồ
    status_inquiry = await agent.create_observation(
      "Bệnh nhân yêu cầu theo dõi lần khám, nhưng không rõ theo cách nào",
    )

    # Yêu cầu agent làm rõ giữa 2 hành trình
    await status_inquiry.disambiguate([scheduling_journey, lab_results_journey])
```

Bây giờ, nếu bệnh nhân hỏi một cách mơ hồ về việc theo dõi, agent sẽ yêu cầu họ làm rõ liệu họ có muốn đặt lịch hẹn hay xem kết quả phòng thí nghiệm của họ hay không.

Khởi động lại chương trình, mở trình duyệt của bạn và điều hướng đến http://localhost:8800 để tương tác với agent của bạn. Hãy thử nói điều gì đó như, "Tôi cần theo dõi lần thăm khám cuối cùng của mình" và xem agent phản hồi bằng gì.

<img src="images/Disambiguation.png" alt="Disambiguation">

## 3.6 Hướng dẫn Toàn cục (Global Guidelines)

Có những quy tắc áp dụng cho mọi lúc, không chỉ trong một hành trình cụ thể. Ví dụ: bạn có thể muốn cung cấp thông tin về các nhà cung cấp bảo hiểm một cách đầy đủ thông tin.

Thêm vào hàm main

```python
await agent.create_guideline(
    condition="Bệnh nhân hỏi về bảo hiểm",
    action="Liệt kê các bên bảo hiểm chấp nhận và bảo họ gọi văn phòng để biết chi tiết",
    tools=[get_insurance_providers]
)
await agent.create_guideline(
    condition="Bệnh nhân hỏi chuyện không liên quan đến y tế",
    action="Lịch sự từ chối và không tham gia vào yêu cầu đó.",
)
```
