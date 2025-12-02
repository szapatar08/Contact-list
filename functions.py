class verifications:
    def not_empthy(_list):
        if not _list:
            print("There are not contacts added\n")
            return False
        else:
            return True
        
    def search(_list,key,value):
        for i in range(len(_list)):
            if value == _list[i][key]:
                return True, i
        return False, "There are not contacts with that name\n"
        
class contacts:
    def add(_list,name,number):
        _list.append({"name":name,"number":number})
        print("Contact sucessfully added\n")
    
    def update(_list,new_number,i):
        _list[i]["number"] = new_number
        print("Contact sucessfully updated\n")

    def show(_list):
        for i in range(len(_list)):
            print(f"Name: {_list[i]["name"]} | Number: {_list[i]["number"]}")
        print("")

    def remove(_list,i):
        _list.pop(i)
        print("Contact sucessfully removed\n")

class txt:
    def write(file,_list):
        with open(file, "w") as writer:
            for i in _list:
                writer.write(f"{i}\n")
                print("")
    
    def read(file,_list):
        with open(file,"r") as reader:
            for i in reader:
                i = i.strip()
                if i:
                    _list.append(eval(i))