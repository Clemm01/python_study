# Task_01
name="  JOHn  ."
name_clean=name.replace('.','').strip().lower()
print(name_clean)


# Task_02
sentence_one="The Dog Breed is German Shepherd"
s1_clipped=sentence_one[8:23]
print(s1_clipped)

sentence_two = "Defeats for the Clinton forces, this was her moment of triumph"
s2_clipped=sentence_two[16:30]
print(s2_clipped)

# Task_03
sentence_three="The lazy dog; ran so fast; it hit the wall."
s3_clipped=sentence_three.split(';')
print(s3_clipped)
print(len(s3_clipped))

# Task_04
first_name="  Joh.n"
last_name="   Do,e"
full_name=first_name.strip().replace('.','').capitalize()+" "+last_name.strip().replace(',','').capitalize()
print(full_name)

# Task_05
r = '["E","W","C"]'
r2 = r.replace('[','#').replace(']','').replace('"','').replace(',','')
print(r2)