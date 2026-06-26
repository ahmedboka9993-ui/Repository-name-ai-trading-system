import zipfile
import os

with zipfile.ZipFile('OKComputer_AI_Trading_System_Blueprint.zip', 'r') as zip_ref:
    zip_ref.extractall('.')
print("Done unzipping!")
