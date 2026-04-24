import statistics


notas = [7,8,9,6,10,7,8]

                    #soma todos valores e divide pelaa quantidade 
mediaAritimetica = statistics.mean(notas)

        #ordena os valores e pega do meio se for par tira a media do dois do centro
mediana = statistics.median(notas)

            #valores que mais aparece
maisAparece = statistics.mode(notas)


desvioPadrao = statistics.stdev(notas)


desvioPadraoQuadrado = statistics.variance(notas)

print(mediaAritimetica)
print(mediana)
print(maisAparece)
print(desvioPadrao)
print(desvioPadraoQuadrado)
