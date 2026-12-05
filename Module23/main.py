import uvicorn
import cliiient

def main():
    uvicorn.run(client,host='127.0.0.1',port=800)

if __name__=="__main__":
    main()