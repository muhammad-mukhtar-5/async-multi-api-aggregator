import asyncio, httpx

async def fetch(client, url):
    response = await client.get(url)
    return response.json()

async def main():
    urls = [
        "https://catfact.ninja/fact",
        "https://official-joke-api.appspot.com/random_joke"
    ]
    try:        
     async with httpx.AsyncClient() as client:
         results = await asyncio.gather(
             *(fetch(client, url) for url in urls)
         )
     for result in results:
         if 'fact' in result:        
             print(f"Cat Fact: {result['fact']}")
         elif 'setup' in result and 'punchline' in result: 
             print(f"Joke: {result['setup']} - {result['punchline']}")
         
        
         
    except httpx.HTTPError as e:
        print(f"An error occurred: {e}")    
asyncio.run(main())


        
