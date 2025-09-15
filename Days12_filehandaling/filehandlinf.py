#read mode('r)
# file_txt=open("file.txt",'r')
# file_read=file_txt.read()
# print(file_read)
# file_txt.close()

#write('w'):overwrite the existing data
# file_txt=open("file.txt",'w')
# file_txt.write("Ranish")
# file_txt.close()


#append('a'):add data at the end of the file, does not overwrite the existing data like write
file_txt=open("file.txt",'a')
file_txt.write("Bhattarai")
file_txt.close()

