import json



def save_to_file(content, fileName):
    with open(fileName , "w") as my_saved_files:
        json.dump(content,my_saved_files)


# save_to_file(worker_INFO , "saved_files.txt")



def read_file(filename):
    with open(filename , "r") as data_tobe_read:
         data_=json.load(data_tobe_read)

    print(data_["workerInfo"][0])



# read_file("store.txt")

                  







