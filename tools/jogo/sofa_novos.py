"""Elencos do Sofascore coletados em 22/12 (página do clube > Jogadores), no formato 'Nome|id;Nome|id'. Lidos por sofa_ids.py (acrescenta a T)."""
NOVOS = {}
def add(clube, linhas):
    NOVOS[clube] = [(x.rsplit('|', 1)[0], x.rsplit('|', 1)[1]) for x in linhas.strip().split('\n') if '|' in x]
add('River Plate', """Rafael Borré|560116
Lucas Beltrán|962029
Agustín Ruberto|1482434
Sebastián Driussi|358938
Thiago Almada|944660
Ángel Correa|316152
Aníbal Moreno|977677
Fausto Vera|930690
Tobías Andrada|2110330
Mauro Arambarri|385888
Juan Cruz Meza|2082116
Tomás Galván|1065613
Santiago Espindola|2082111
Juan Portillo|1087037
Lucas Silva|2551065
Lautaro Pereyra|2550382
Thiago Acosta|2276331
Benjamín Rodríguez|2921634
Nicolás Otamendi|74915
Gonzalo Montiel|822933
Marcos Acuña|578560
Lucas Martínez Quarta|795297
Lautaro Rivero|1835781
Francisco Ortega|913647
Tobías Ramírez|1482389
Giovanni González|590404
Facundo González|2276330
Santiago Beltrán|1485255
Ezequiel Centurión|876134""")
add('Boca Juniors', """Enner Valencia|106456
Ángel Romero|1197041
Carlos Palacios|905487
Leonel Flores|2050769
Miguel Merentiel|892275
Adam Bareiro|871580
Sebastián Villa|839983
Milton Giménez|1092308
Leandro Paredes|255389
Tomás Aranda|2050771
Milton Delgado|1819597
Santiago Ascacíbar|830667
Alan Velasco|976496
Williams Alarcón|936534
Rodrigo Battaglia|158257
Camilo Rey Domenech|1482426
Tomás Belmonte|881169
Juan Ramírez|174961
Lautaro Di Lollo|1217939
Facundo Herrera|2050768
Lautaro Blanco|989865
Dylan Gorosito|1482422
Marco Pellegrino|1095023
Ayrton Costa|976485
Leandro Lozano|981018
Nicolás Figal|579350
Malcom Braida|994453
Matias Satas|2082482
Agustín Heredia|922439
Álvaro Montero|926238
Agustín Marchesín|47339
Leandro Brey|1182102
Javier García|31967""")
add('Peñarol', """Matías Arezo|975814
Gonzalo Gelini|2454255
Abel Hernández|48547
Facundo Batista|925014
Luciano González|1482386
Brandon Alvarez|2222486
Leonardo Fernández|846411
Cristian Jaime|2309791
Luis Miguel Angulo|1113346
Jonathan Rodríguez|340395
Diego Laxalt|333589
Thiago Espinosa|1845882
Franco González|1102602
Eric Remedi|796096
Nicolás Fernández|846419
Jesús Trindade|924855
Leandro Umpierrez|1475132
Eduardo Darias|1066256
Javier Cabrera|340087
Stiven Muhlethaler|1482414
Tomas Olase|1475134
Germán Pezzella|158241
Mauricio Lemos|385916
Nahuel Herrera|1199283
Lucas Ferreira|1023053
Maximiliano Olivera|158621
Brian Barboza|2082057
Lucas Hernández|869208
Franco Romero|924860
Facundo Alvez|2087132
Ignacio Alegre|1482382
Washington Aguerre|311402
Sebastián Britos|161675""")
add('Estudiantes', """Joaquín Correa|249929
Edwuin Cetré|927790
Lucas Alario|249893
Brian Aguirre|1084962
Guido Carrillo|174519
Adolfo Gaich|940692
Miguel Monsalve|1066620
Baltasar Rodriguez|1201515
Tiago Palacios|1018468
Gabriel Neves|875294
Jalil Elias|797031
Joaquín Tobio Burgos|1836758
José Sosa|22981
Alexis Castro|801037
Fabricio Pérez|1836754
Ezequiel Piovi|359098
Bautista Kociubinski|1086935
Leandro Alcaraz|2808611
Tomás Palacios|1173598
Marcos Rojo|46998
Eros Mancuso|1116624
Gastón Benedetti|1018407
Santiago Núñez|1161819
Valente Pierani|1597276
Santiago Arzamendia|887429
Leandro González Pírez|158259
Ramiro Funes Mori|252313
Eric Meza|941092
Joaquin Pereyra|1818780
Fernando Muslera|28381
Fabricio Iacovich|1185969
Rodrigo Borzone|1485396""")
add('LDU Quito', """Deyverson|270287
Janner Corozo|868275
Michael Estrada|860561
Paul Durán|1475157
Ruddy Mina|1835658
Gabriel Villamil|964296
Jesús Pretell|924782
Fernando Cornejo|924509
Ederson Castillo|1913695
Alejandro Tobar|1464817
Alexander Alvarado|826826
Juan Rodríguez|1482435
Lucas Rodríguez|860641
Yerlin Quinonez|1416329
Sebastián González|1116579
Ivan Zambrano|925612
Kevin Velasco|1185054
Ricardo Adé|839638
Marcelo Weigandt|962030
Luis Segovia|827141
José Carabalí|1017480
José Quintero|805485
Leonel Quiñónez|922853
Gian Franco Allala|1009586
Richard Mina|937863
Josué Cuero|1142359
Patrick Ortiz|1475156
Gonzalo Valle|925484
Alexander Domínguez|33567
Alexis Villa|1067803""")
add('Racing', """Adrián Martínez|906811
Lautaro Díaz|992093
Duván Vergara|819149
Tomás Conechny|822607
Elías Torres|1213809
Valentín Carboni|1153083
Matías Zaracho|859970
Leonel Pérez|1471214
Matko Miljevic|1146881
Ulises Ortegoza|1169586
Gastón Lodico|922460
Matías Kranevitter|295159
Alejandro Tello|2082120
Adrián Fernández|1121463
Alan Forneris|1868531
Leandro Cordoba|2469039
Marco Di Cesare|1017460
Pacha|542634
Juan Barinaga|974729
Matías Pérez|989208
Mateo Martinez|2082109
Gonzalo Escudero|1482416
Nazareno Colombo|913596
Ezequiel Cannavo|1094180
Ignacio Rodríguez|1113236
Facundo Cambeses|836159
Matías Tagliamonte|871837""")
add('Libertad', """Lorenzo Melgarejo|156994
Luciano Nequecaur|340529
Ivan Ramirez|2060459
Gustavo Aguilar|979849
Rodrigo Acuña|2543309
Oscar Rodrigo Vera|1500139
Agustín Manzur|924010
Elvio Vera|1172485
Marcelo Fernandez|1104732
Iván Franco|924933
Rodrigo Villalba|1390302
Federico Carrizo|341065
Pedro Villalba|1511200
Hugo Fernández|891852
Álvaro Campuzano|988862
Lucas Sanabria|885535
Amin Molinas|1485265
Hernesto Caballero|1082823
Joaquin Bogarin|1485277
Cristhian Martínez|1485138
Joaquín Bogarín|2641538
Robert Rojas|874964
Nicolás Freire|316414
Alan Benítez|312824
Gilberto Flores|1106585
Matías Espinoza|925109
Alexis Fretes|1464239
Estiven Villalba|2451662
Néstor Giménez|1177420
Thiago Fernandez|1485296
Elias Diaz|2109004
Jose Estigarribia|2833764
Rodrigo Morínigo|887437
Ángel González|1003057
Victor Rojas|1485299""")
add('Cerro Porteño', """Pablo Vegetti|583974
Sergio Araujo|122621
Juan Iturbe|146415
Harold Santiago Mosquera|836164
Jonatan Torres|802861
Gabriel Aguayo|1199266
Fredy Noguera|1382425
Carlos Franco|2057377
Enzo González|2669160
Agustín Almendra|922440
Mateo Klimowicz|895228
Cecilio Domínguez|333367
Ignacio Aliseda|940697
Piris da Motta|805216
Cristhian Paredes|822782
Jorge Morel|1175757
Gastón Giménez|789415
Ariel Gamarra|1412474
Cesar Bobadilla|1835873
Derlis Rodríguez|925271
Carlos Chena|2543315
Nelson Eliseche|2051542
Amín Cristaldo|2223252
Amin Cristaldo|2267453
Santiago Jesus Báez Veron|2773520
Thiago Fossati|2923656
Alex Fernando Franco Zayas|2033559
Fabricio Domínguez|939934
Gustavo Velázquez|805427
Blás Riveros|805202
Lucas Quintana|1199279
Lucas Merolla|833542
Marcelo Chaparro|2468956
Alexis Cañete|1547104
Iván Ramírez|885533
Guillermo Benitez|830583
Abel Luciatti|340727
Josué Servín|1835876
Vctor Ariel Sanchez Bogado|2543463
Álvaro Espínola|2267357
Roberto Fernández|840027""")
add('Atlético Nacional', """Alfredo Morelos|831085
Cristian Arango|247903
Ian Poveda|907464
Emanuel Benitez|2797442
James Rodríguez|107414
Juan Manuel Rengifo|1388937
Edwin Cardona|153793
Matheus Uribe|247773
Marlos Moreno|818942
Jorman Campuzano|924420
Jose Rafael Escorcia|2169677
Nicolás Rodríguez|1175012
Andrés Sarmiento|842663
Elías Cabrera|1201391
Kevin Parra|1185972
Elkin Rivero|1940903
Juan Zapata|983231
Felipe Marin|2290358
Jhoan Quesada|2856556
Milton Casco|122710
Andrés Román|870013
Samuel Velásquez|1185987
William Tesillo|794087
César Haydar|980492
Neider Parra|2205975
Andres Reyes|931708
Yeicar Perlaza|1106547
Xavi Rios|1482337
Franco Armani|221140
Luis Marquinez|1106564
Edwin Fernelis Echeverria Munoz|2875419""")
add('San Lorenzo', """Rodrigo Auzmendi|1019621
Alexis Cuello|965768
Diego Herazo|819165
Branco Salinardi|2031268
Enzo Salas|2726025
Nahuel Romero|2937320
Facundo Farías|1003907
Nahuel Barrios|875236
Facundo Gulli|2188350
Ignacio Perruzzi|2035649
Gustavo del Prete|941460
Nicolás Tripichio|358924
Martín Rio|1083012
Ezequiel Cerutti|340785
Gonzalo Abrego|1084967
Agustin Ladstatter|1990118
Manuel Insaurralde|960297
Juan Rattalino|2037740
Mauricio Cardillo|1201525
Juan Álvarez|881912
Gonzalo Alassia|1096231
Maximo Atrio|2875388
Emiliano Amor|780178
Teo Rodríguez Pagano|1893304
Danilo Arboleda|819093
Mathias de Ritis|1199467
Gastón Alan Hernández|980886
Ezequiel Herrera|1199307
Guzmán Corujo|874970
Nahuel Arias|1485102
Daniel Herrera|1835531
Alejo Cordoba|1836864""")
add('Olimpia', """Gabriel Ávalos|789453
Braian Romero|789435
Derlis González|252843
Sebastián Ferreira|822783
Franco Alfonso|1410924
Tiago Caballero|1468230
Hugo Sandoval|926420
Rubén Lezcano|1393308
Eduardo Delmas|1967941
Richard Sánchez|885612
Rodney Redes|931228
Esteban Matus|1177236
Ivan Leguizamon|1161823
Romeo Benítez|1383222
Richard Ortiz|1197066
César Miño|1482458
Fernando Cardozo|883216
Pedro Zarza|1885523
Juan Fernando Alfaro|1210380
Alex Franco|973736
Javier Domínguez|975220
Sebastián Quintana|1382906
Manuel Romero|1067467
Tim Payne|155882
Mateo Gamarra|1085451
Raúl Cáceres|122971
Alan Rodríguez|990289
Brayan Bentaberry|877589
Gustavo Vargas|1065595
Juan Vera|931608
Cesar Olmedo|1177567
Alexis Vargas|1939549""")
add('Barcelona (EQU)', """Darío Benedetto|122630
Damián Díaz|42454
Tomás Rodríguez|985161
Sergio Díaz|822784
Erick Mendoza|1630784
Luis Cano|975548
Ronald Perlaza|1485501
Klever Caicedo|2559748
Yordi Vernaza|2731031
Eduardo Esterilla|1902120
Héctor Villalba|255471
Jhonny Quiñónez|881847
Joao Rojas|846823
Jandry Gomez|1805536
Johan García|1805534
Tomás Martínez|330867
Matias Lugo|1382065
Jefferson Wila|1892376
Jefferson Intriago|805484
Marcos Mejía|976964
Cristhian Solano|1119725
Jordan Medina|2077587
Dixon Gaspar|1425109
Javier Báez|136758
Byron Castillo|822727
Anibal Chalá|827140
Alex Rangel|1109883
Bryan Carabalí|877439
Gustavo Vallecilla|877584
Jonathan Perlaza|937460
Willian Vargas|928506
Jhonnier Chalá|1461225
José Contreras|789993
Kleber Pinargote Lara|1065598""")
add('América de Cali', """Tomás Ángel|1098316
Daniel Valencia|1102284
Adrián Ramos|38172
Jan Lucumí|1175135
Yojan Garcés|1618699
Damián Zapata|2052683
Frand Carabal|2677505
Samuel Granja|2899699
Yeison Guzmán|870359
Jhon Murillo|796929
Josen Escobar|1526736
Edson Tortolero|861173
Rafael Carrascal|818936
Luis Quiñones|285847
José Cavadia|2034583
Tilman Palacios|2207478
Yani Quintero|1000298
Camilo Amu|2183856
Johan Fernando Molina Balanta|2456780
Mateo Castillo Márquez|1904862
Nicolás Hernández|887155
Marcos Mina|1098198
Dany Rosero|312330
Marlon Torres|869990
Omar Bertel|875914
Brayan Córdoba|933213
Cristian Tovar|873180
Yhormar Hurtado|1100500
Brayan Correa|1542092
Jean Fernandes|807769
Juan Montoya|947086
Jhon Edward Largacha Pena|2456774""")
add('Lanús', """Allan Wlk|1067464
Yoshan Valois|1847518
Lucas Besozzi|1086339
Matías Sepúlveda|846503
Marcelino Moreno|848472
Eduardo Salvio|47334
Agustín Medina|1836915
Felipe Peña Biafore|1065594
Ramiro Carrera|340441
Raúl Loaiza|991270
Agustín Cardozo|851824
Thiago Laplace|1597275
Franco Watson|1018412
Gonzalo Lobos|2470986
Benjamin Acosta|1482428
Agustín Rodríguez|1117166
Facundo Sánchez|1836919
José Canale|877452
Ronaldo De Jesus|1095279
Sasha Marcich|992126
Carlos Izquierdoz|174943
Tomás Guidara|871519
Gonzalo Perez|1048185
Luciano Romero|1836922
Nicolás Morgantini|941545
Mateo Emanuel Ramirez|2875386
Nahuel Losada|384552
Franco Petroli|822590""")
add('Independiente del Valle', """Carlos González|1175756
Djorkaeff Reasco|873890
Yandri Vasquez|1597201
Edwin Quintero|2642070
Holger Quintero|2726109
Steven Gongora|1847764
Edwin Quintero|1892387
Patrik Mercado|1215084
Hólger Quintero|1892388
Jordy Alcivar|925740
Jhegson Méndez|590150
Hugo Quintana|975222
Emerson Pata|1201005
Juan Cazares|158411
Junior Sornoza|155786
Matías Perello|1117084
Jean Arroyo|1130044
Arón Rodríguez|1011412
Ronald Briones|1108522
Youri Ochoa|1201028
Mateo Carabajal|896623
Layan Loor|1184983
Jhon Espinoza|929098
Luis Felipe Zárate|1065601
Richard Schunke|877436
Juan Viacava|988849
Daykol Romero|1066555
Andy Velasco|1211955
Gustavo Cortez|846662
Aníbal Gómez|1597199
Aldair Quintana|844584
Guido Villar|871807
Miguel Peralta|1836849""")
add('Millonarios', """Rodrigo Contreras|293341
Leonardo Castro|827806
Andrey Estupiñán|944462
Santiago Giordana|789880
Juan Cuadrado|47743
Daniel Ruiz|1098305
Rodrigo Ureña|220465
Darwin Quintero|787564
David Macalister Silva|822108
Francisco Chaverra|977812
Leonai|1021850
Mateo García|950544
Stiven Vega|590354
Julian Angulo|1175035
Sebastián del Castillo|1835659
Juan Pereira|974041
Andrés Llinás|982821
Carlos Sarabia|1888931
Stiven Barreiro|286231
Jorge Arias|355842
Jhonier Guerrero|1441809
Sebastián Valencia|1904872
Danovis Banguero|34090
Sergio Mosquera|351426
Samuel Martín|2216096
Alex Moreno|1156248
Javier Burrai|174421
James Aguirre|829877
Jhostin Diaz|2651198""")
add('Junior', """Luis Muriel|119242
Teófilo Gutiérrez|47099
Francisco Fydriszewski|594430
Joel Canchimbo|1562435
Guillermo Paiva|891851
Kevin Perez|998506
Jannenson Sarmiento|1466270
Yimmi Chará|248069
Déiber Caicedo|906010
Cristian Barrios|910158
Bryan Castrillón|954761
Fabián Ángel|878536
Guillermo Celis|329583
Jesús Rivas|882616
Kevin Pérez|991859
Juan David Ríos|829864
Harold Rivera|162563
Jermein Peña|995299
Pablo Ortíz|1065265
Daniel Rivera|1174986
Edwin Herrera|931354
Jean Carlos Pestaña|882658
Yeison Suárez|819096
Andrés Schmalbach|2171482
Daniel Socarras|2477778
Fabian David Correa Gamero|2677496
Mauro Silveira|846694
Jefersson Martínez|247715
Jaime Acosta|1160556""")
add('Sporting Cristal', """Hernán Barcos|31175
Michael Hoyos|105717
Santiago González|937859
Luis Iberico|901019
Irven Ávila|133862
Diego Otoya|1464244
Jair Moretti|1482472
Josemaria Mellan|2399675
Yoshimar Yotún|46988
Maxloren Castro|1650235
Martín Távara|874988
Cristian Benavente|255997
Gabriel Santana|243459
Christofer Gonzáles|345779
Catriel Cabellos|1415942
Ian Wisdom|1477138
Juan Manuel Cuesta|978991
Agustín Álvarez|957952
Yamir Del Valle|1483025
Gerson Castillo|2020023
Lionel Herrera|2125250
Miguel Araujo|370226
Luis Abram|790031
Cristiano|886239
Anderson Villacorta|1170888
Juan Cruz Gonzalez|892451
Rafael Lutiger|978549
Leandro Sosa|828836
Leonardo Díaz|1128897
Duham Ballumbrosio|2175828
Joao Cuenca|1991592
Fabrizio Lora|1502585
Carlos Salgado|2366559
Joao Cuenca|2166660""")
add('Rosario Central', """Enzo Copetti|860045
Tomás Badaloni|927212
Marco Rubén|32934
Santiago Segovia|1819633
Ángel Di María|30027
Vicente Pizarro|986754
Jaminton Campaz|877299
Franco Ibarra|989796
Franco Cervi|557008
Julián Fernández|1177433
Alan Rodríguez|874576
Giovanni Cantizano|1836624
Pol Fernández|250231
Federico Navarro|963280
Gaspar Duarte|1836623
Lautaro Osorio|2921490
Gastón Ávila|975526
Ignacio Ovando|2048634
Juan Giménez|1482411
Agustín Sández|1066556
Alvaro Guich|2456594
Facundo Mallo|877400
Emanuel Coronel|895593
Juan Komar|376734
Alexis Soto|824513
Ulises Ciccioli|1157632
Sebastián Zaracho|926882
Elías Verón|2353018
Luca Raffin|1546204
Jeremías Ledesma|341097
Axel Werner|250219
Damian Fernandez|1836619""")
add('Deportes Tolima', """Luis Sandoval|848048
Jorge Hurtado|1174900
Sergio Armando Aguayo Castillo|2045591
Adrián Parra|830255
Jader Valencia|886565
Edwar López|924950
Jeinner Fuentes|1490345
Santiago Urrutia|2670685
Breiner de Jesus Cotes|2937464
Luis Sánchez|963525
Sebastián Guzmán|924567
Brayan Rovira|818941
Kelvin Florez|1388938
Homer Martinez|846432
Ever Valencia|819152
Cristian Trujillo|931707
Victor Reyes|2038229
Víctor Ocampo|819177
Yordan Osorio|789958
Junior Hernández|973723
Jherson Mosquera|1015662
Daniel Pedrozo|1174882
Jan Ángulo|1478219
Anderson Angulo|925127
Cristian Arrieta|819133
Juan Mera|1116611
Shean Barbosa|1902420
Santiago Cabezas|2550354
Anderson Ibargüen|2687501
Miguel Ortega|855919
Neto Volpi|243507""")
add('U. de Chile', """Eduardo Vargas|37006
Juan Martín Lucero|359024
Octavio Rivero|790149
Vicente Ramirez|2578226
Diego Cofre|2677501
Charles Aránguiz|18304
Agustín Arce|1388813
Javier Altamirano|925337
Maximiliano Guerrero|906105
Gonzalo Reyna|2266387
Marcelo Díaz|26480
Ignacio Vásquez|1482412
Israel Poblete|589542
Tobías Reinhart|946304
Lucas Barrera|2578228
Marcelo Morales|1087387
Fabián Hormazábal|818897
Igor Lichnovsky|221566
Bianneider Tamayo|1475072
Matías Zaldivia|789979
Nicolás Ramírez|831012
Nicolás Fernández|889500
Diego Vargas|1482432
Gabriel Castellón|805183
Cristopher Toselli|26457""")
add('Nacional (URU)', """Maximiliano Gómez|805245
Maximiliano Silvera|1121489
Rubén Botta|249829
Pável Núñez|2041941
Tiziano Correa|1190239
Andrew Pereira|1484081
Agustín dos Santos|2031265
Bruno Zuculini|249409
Luciano Boggio|980190
Tomas Veron Lupi|971175
Rodrigo Martínez|2082094
Alejandro Martínez|1110829
Luciano González|2082085
Lucas Rodríguez|586672
Santiago Silva|1381958
Juan García|1893797
Nahuel Gelos|2239243
Sebastián Coates|47443
Gastón Martirena|1017433
Francisco Calvo|156400
Agustín Rogel|875293
Camilo Cándido|924073
Tomás Viera|1808271
Emiliano Ancheta|932490
Nicolás Rodríguez|247195
Luciano Rodríguez|1836846
Luciano Rodriguez|2058219
Benjamín Núñez|2660870
Luis Mejía|144800
Alexis Martín Arias|340849
Ignacio Suárez|993293""")
#--novos--
