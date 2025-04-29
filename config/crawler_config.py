class TraceMineralsCrawler:
    start_url = "https://www.traceminerals.com/collections/all"

    async def parse_product(self, response):
        return {
            "url": response.url,
            "title": response.css("h1.product-single__title::text").get(),
            "price": response.css("span.product-single__price::text").get(),
            "description": response.css("div.product-single__description").get(),
            "category": " > ".join(response.css("nav.breadcrumb a::text").getall())
        }
