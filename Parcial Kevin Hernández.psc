Algoritmo Parcial
	num<-Aleatorio(1,100)
	Escribir "El numero dado es ",num
	si num >=90 Entonces
		Escribir "Excelente"
	SiNo
		si num >80 y num<90 Entonces
			Escribir "Muy bueno"
		SiNo
			si num >=70 y num<79 Entonces
				Escribir "Aprobado"
			SiNo
				si num >=60 y num<69 Entonces
					Escribir "Recuperación"
				SiNo
					Escribir "Reprobado"
				FinSi
			FinSi
		FinSi
	FinSi
FinAlgoritmo