# from fastapi import Continue
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 
import os
import shutil

app = FastAPI()


# connect with react CORS, 
# only i access, browser stop other, this is called cors

# setup middleware(bodyguard)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # they allow
    allow_methods=["*"],        # they do anything- get,post,etc..
    allow_headers=["*"],        # they take anything
)

@app.post("/organize")
def organize_files():
    path = '/Users/niteshr/download/parthq'
    files = os.listdir(path)

    for file in files:
        filename, extansion = os.path.splitext(file)
        extension = extension[1:]
        if not extension: continue

        target_folder = os.path.join(path,extension)
        if not os.path.exists(target_folder):
            os.makedirs(target_folder)

        shutil.move(os.path.join(path,file), os.path.join(target_folder, file))

    return {"message": "Success! Folder organized."}

# # path of my file
# path = '/Users/niteshr/Downloads/pathq/1 Successful Product Manager Resume Example And Writing Tips for 2026_files'

# # file in list
# files = os.listdir(path)

# for file in files:      # acces each file
#     filename, extension = os.path.splitext(file)    # split in 2

#     # remove point from extension, 1: means 1 se start hoga 0 ht gya -slicing
#     extension = extension[1:]
    
#     # if no ext, if folder so -left it
#     if extension == "":
#         continue

#     # if folder -good,
#     # if not -make new
#     if os.path.exists(path + '/' + extension):
#         shutil.move(path + '/' + file, path + '/' + extension + '/' + file)
#     else:
#         os.makedirs(path + '/' + extension)
#         shutil.move(path + '/' + file, path + '/' + extension + '/' + file)


# # import os

# # import shutil

# # path = '/Users/niteshr/Downloads'
# # if os.path.exists(path + '/' ext)