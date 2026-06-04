data= open("data.txt" , "r")

information= data.readlines()

data.close()

striped_CSV=[info.strip() for info in information[1:] if info.strip()]
print(striped_CSV)

split_CSV=[ word.split(",") for word in striped_CSV]
print(split_CSV)


for I in split_CSV:
    WORKER_ID=I[0]
    name=I[1]
    Salary=I[2]
    JOB=I[3]
    print(f"{WORKER_ID} , {name} is {JOB} with ${Salary} per month") 

sample_csv=", ".join(["123/67" , "zerihun" ,  "11345", "Data science"]) 
print(sample_csv)
  





















 
  