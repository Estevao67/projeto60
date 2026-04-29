funcionario = [{"nome":"Rafael" , "salario": 15000},
               {"nome":"Joao", "salario": 5001},
               {"nome":"Saad", "salario": 4000}]
for i in funcionario:
    if i['salario'] > 5000:
        print(i['nome'])
