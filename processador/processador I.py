temp = int(input("Qual o tempo do processador?"))
job1 = int(input("Qual o tempo da primeira tarefa?"))
job2 = int(input("Qual o tempo da segunda tarefa?"))

while job1 > 0 or job2 > 0:
    if job1 > 0:
        job1 -= temp
        if job1 < 0:
            job1 = 0
        print(f"Job1 passou pela CPU. Job1 - {temp}. Faltam {job1}")
        
    if job2 > 0:
        job2 -= temp
        if job2 < 0:
            job2 = 0
        print(f"Job2 passou pela CPU. Job2 - {temp}. Faltam {job2}")
    
    if job1 == 0 and job2 == 0:
        print("Tarefa concluida!")
    

    
    
