from fastapi import FastAPI
from urllib.parse import urlparse, parse_qs


par_dict = dict()
query_dict = dict()



def parser(url):
    parsed_url = urlparse(url)
    path = parsed_url.path
    scheme = parsed_url.scheme
    host = parsed_url.netloc
    if scheme == "" or host == "":
        return None
    if path == "":
        path = "/"
    return path,parse_qs(parsed_url.query,keep_blank_values=True)

app = FastAPI()


@app.get("/urls")
async def get_dict():
    return {"endpoints": par_dict,"parameters": query_dict}

@app.post("/urls")
async def url_parsing(urls: list[str]):
    update_dict(urls,par_dict,query_dict)
    return {"endpoints": par_dict,"parameters": query_dict}

@app.delete("/urls")
async def del_dict():
    par_dict.clear()
    query_dict.clear()
    return "dictionaries cleared"

def update_dict(url_list,par_dict,query_dict):
     for x in url_list:
          result = parser(x)
          if(result == None):
                continue
          path,params=result
          par_dict[path] = par_dict.get(path,0) + 1
          for i in params:
            query_dict[i] = query_dict.get(i,0) + len(params[i])

          
