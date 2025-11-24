from dotenv import load_dotenv
load_dotenv()

# main.py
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

        # Thêm guideline thứ hai
        await agent.create_guideline(
            condition="khách hàng hỏi về giá xe",              # Khi nào kích hoạt
            action="cung cấp thông tin về giá xe"              # Agent phải làm gì
        )

asyncio.run(main())