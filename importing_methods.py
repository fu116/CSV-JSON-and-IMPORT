from utils.common import file_operations
worker_INFO=[


    {"name":"alemu", "age": "27" , "slary" : 250 },
    {"name":"abebe", "age": "30" , "slary" : 350 },


 ]


file_operations.save_to_file(worker_INFO , "saved_files.txt")
file_operations.read_file("store.txt")  

                   