school = {'id1':{'Name':'Shivam','Class':'iv', 'Subject':'math:'},
    'id2':{ 'Name':'Shivani','Class':'ii' , 'Subject':'codingal'},
        'id3':{'Name':'Ahmed','Class':'vi','Subject':'english'}}
result = {}
for key ,value in school.items():
    if value not in result.values():
        result[key] = value
print(result)