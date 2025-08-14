from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode
from crawl4ai.markdown_generation_strategy import DefaultMarkdownGenerator
from dataclasses import dataclass
from openai import OpenAI
from dotenv import load_dotenv
from pydantic_ai.agent import Agent
from openai import AsyncOpenAI
from prompt import prompt
import json
import os
load_dotenv()
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
@dataclass
class Deps:
    openai: AsyncOpenAI

agent = Agent('openai:gpt-4o-mini',system_prompt=prompt, deps_type=Deps)

@agent.tool
async def crawl_url(ctx, url: str):
    """Crawl a single URL and return its full markdown content."""
    browser_config = BrowserConfig(
        headless=True,
        verbose=False,
        extra_args=["--disable-gpu", "--disable-dev-shm-usage", "--no-sandbox"],
    )

    markdown_generator = DefaultMarkdownGenerator(
        options={
            "ignore_links": True,
            "ignore_images": True,
        }
    )
    print('mast')

    crawl_config = CrawlerRunConfig(
        excluded_tags=["footer", "header"],
        markdown_generator=markdown_generator,
        cache_mode=CacheMode.BYPASS,
    )

    crawler = AsyncWebCrawler(config=browser_config)
    await crawler.start()  
    try:
        result = await crawler.arun(
            url=url,
            config=crawl_config
        )
        return json.dumps(result)
    finally:
        await crawler.close()
