import uvicorn

def main():
    uvicorn.run("api.app:app")

if __name__ == "__main__":
    main()
