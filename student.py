option=0
while(option!=6):
    print("1.Add student\n" \
    "2.View all students\n" \
    "3.Search student\n" \
    "4.Update student\n" \
    "5.Delete student\n" \
    "6.Exit\n")

    option=int(input("Choose an option(1-6): "))

    #Add new data
    if(option==1):
        id=input("Enter student's ID: ")+" "
        name=input("Enter student's name: ")+" "
        age=input("Enter student's age: ")+" "
        course=input("Enter student's course: ")+" "
        marks=input("Enter student's marks: ")+"\n"
        data_list=[]
        data_list.append(id )
        data_list.append(name)
        data_list.append(age)
        data_list.append(course)
        data_list.append(marks)
   
        with open("student_data.txt","a") as f:
            f.writelines(data_list)

    #Print all the data

    if(option==2):
        with open("student_data.txt") as f:
            print(f.read())

    #For search a student

    if(option==3):
        search=input("Enter ID to search that student: ")
        with open("student_data.txt") as f:
            while(id!=search):
                line=f.readline()
                if(search in line):
                    print(line)
                    break

    #For updation

    if(option==4):
        search=input("Enter ID to search that student: ")
        updated_data=[]
        newData=[]

        with open("student_data.txt","r")as f:
            lines=f.readlines()
            for line in lines:
                data=line.split()
                if(data[0]==search):
                    print("1. Update name\n"
                    "2. Update age\n"
                    "3. Update course\n"
                    "4. Update marks\n"
                    "5. Update all data\n")
                    change=int(input("Choose an option for updation: "))

                    if(change==1):
                        data[1]=input("Enter new name: ")
                        correct=" ".join(data)
                        updated_data.append(correct)
                        updated_data.append("\n")
                    elif(change==2):
                        data[2]=input("Enter new age: ")
                        correct=" ".join(data)
                        updated_data.append(correct)
                        updated_data.append("\n")
                    elif(change==3):
                        data[3]=input("Enter new course: ")
                        correct=" ".join(data)
                        updated_data.append(correct)
                        updated_data.append("\n")
                    elif(change==4):
                        data[4]=input("Enter new marks: ")
                        correct=" ".join(data)
                        updated_data.append(correct)
                        updated_data.append("\n")
                    elif(change==5):
                        newData=[]
                        newData.append(search)
                        newData.append(input("Enter new name: "))
                        newData.append(input("Enter new age: "))
                        newData.append(input("Enter new course: "))
                        newData.append(input("Enter new marks: "))
                        correct=" ".join(newData)
                        updated_data.append(correct)
                        updated_data.append("\n")
                        
                    else:
                        print("invalid option..!!")   

                else:
                    correct=" ".join(data)
                    updated_data.append(correct)
                    updated_data.append("\n")

        with open("student_data.txt","w")as f:
            f.writelines(updated_data)
            print("Data updated successfully..!!")

    #For deletion
    if(option==5):
        not_deleted=[]
        del_id=input("Enter ID of student for deletion: ")
        with open("student_data.txt")as f:
            lines=f.readlines()
            for line in lines:
                data=line.split()
                
                if(data[0]==del_id):
                    print("Data found\n" \
                    "Deleted successfully..!!")

                else:
                    correct=" ".join(data)
                    not_deleted.append(correct)
                    not_deleted.append("\n")            
        with open("student_data.txt","w")as f:
            f.writelines(not_deleted)
            print("Data deleted successfully..!!")   

    if(option>6 or option<1):
        print("Please choose a valid option..!!")


            


                
        
