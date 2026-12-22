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
add('Alianza Lima', """Paolo Guerrero|338
Eryc Castillo|338957
Luis Ramos|984107
Federico Girotti|966164
Kevin Quevedo|876929
Alan Cantero|1084961
Gaspar Gentile|895364
Geray Motta|2039305
Jairo Vélez|542636
Esteban Pavez|339681
Piero Cari|2039604
Alessandro Burlamaqui|1000289
Fernando Gaibor|106461
Jesús Castillo|913398
Jean Pierre Archimbaud|589448
Christian Neira|931776
Luis Advíncula|149850
Renzo Garcés|874985
Nicolás Díaz|924530
Mateo Antoni|1116589
Marco Huamán|1090720
Gianfranco Chávez|874984
D'Alessandro Montenegro|1650222
Josué Estrada|339163
Cristian Carbajal|977086
Jhoao Velasquez|1201012
Jonathan García|1483023
Alejandro Duarte|339155
Ángel de la Cruz|1387040
Fabrisio Mesías|1641224""")
add('Argentinos Juniors', """Alan Alcaraz|2550468
Gastón Verón|924198
Tomás Molina|833194
Ryoga Kida|1388645
Facundo Jainikoski|2163574
Matías Giménez Rojas|977680
Diego Porcel|1835865
Gino Infantino|1086992
Hernán López Muñoz|981007
Federico Mancuello|122615
Gabriel Florentín|985008
Kevin Gutiérrez|914145
Nicolas Oroz|558790
Facundo Carrizo|2338324
Joaquin Gho|1094993
Emiliano Viveros|1117022
Mateo Maldonado|2465603
Francisco Álvarez|871788
Luciano Sánchez|933158
Alan Núñez|1116982
Claudio Bravo|830603
Mateo Mendoza|1467092
Franco Paredes|989717
Franco Vázquez|1485215
Kevin Coronel|1485234
Erik Godoy|249427
Sebastián Prieto|946305
Santino Gianini|2469215
Brayan Cortés|247959
Gonzalo Siri Payer|1179169
Agustín Mangiaut|1485187""")
add('Independiente Medellín', """Jeison Medina|925147
Jackson Martínez|46819
John Edwin Montaño|1482355
Carlos Lucumi|1087330
Enzo Larrosa|1089286
Geronimo Mancilla|2183865
Heider Vallecilla|2597106
Juan Fernando Quintero|221162
Juan Córdoba|1162190
Agustín Martegani|984926
Yony González|351432
Daniel Cataño|829884
Halam Loboa|2147451
Léider Berrío|1170682
Didier Moreno|158585
Baldomero Perlaza|285611
Esneyder Mena|875765
Diego Moreno|819139
Keiner Klinger|2468738
Frank Fabra|247741
Kevin Mantilla|1117066
Hayen Palacios|930464
Joaquin Varela|805213
Luis Escorcia|1470059
Alfonso Simarra|1130758
Jhan Mena|2178872
Eddie Mina|2941461
Salvador Ichazo|158605
Eder Chaux|312338
Simón Romero|2277839""")
add('Santa Fe', """Hugo Rodallega|15668
Franco Fagúndez|1116629
Nahuel Bustos|859961
Maximiliano Lovera|839582
Martin Palacios|2194121
Omar Fernández|805265
Emerson Rodríguez|1082956
Daniel Torres|125813
Alexis Zapata|353296
Jader Obrian|927835
Kilian Toscano|1185985
Yilmar Velázquez|975633
Luis Angel Palacios|1130300
Ewil Murillo Renteria|1088687
Leandro Angulo|1175146
Cristhian Portocarrero|2552496
Helibelton Palacios|329597
Kevin Balanta|819106
Juan Quintero|589394
Emanuel Olivera|129500
Christian Mafla|340757
Ivan Scarpeta|1021384
Jeison Angulo|589390
Luis Renteria|1475280
Victor Moreno|1100346
Mateo Puerta|841081
Jean Carlos Caicedo|2677497
Andrés Mosquera|829878""")
add('Tigre', """Ian Subiabre|1482381
Ignacio Russo|1087005
Jeronimo Domina|1200744
Mauro Méndez|979827
Alfio Oviedo|887430
Manuel Fernandez|2036719
Ignacio Peluffo|2322664
Gonzalo Martínez|789871
Santiago López|1482391
Jabes Saralegui|1415737
Tiago Serrago|1655111
Simón Rivero|1131035
Santiago González|1485735
Nicolas Dubersarsky|1613965
Bruno Leyes|1130268
Martín Garay|992080
Sebastián Medina|986736
Juan Villalba|1482409
Guillermo Soto|924526
Alan Barrionuevo|1110289
Ramón Arias|158625
Joaquín Laso|789853
Gonzalo Requena|1479428
Federico Álvarez|330857
Valentín Moreno|1485717
Ángelo Marchese|1860469
Tomas Fernandez|1485715
Luciano Minniti|2183258
Felipe Zenobio|992071
Lautaro Morales|989206""")
add('Platense', """Nico López|255881
Tomas Nasif|1835787
Bruno Sepúlveda|981451
Gonzalo Lencina|974691
Luciano Giménez|1182435
Leonardo Heredia|895720
Augusto Lotti|824456
Manuel Tucker|1613377
Juan Gauto|1018426
Franco Zapiola|1212545
Héctor Bobadilla|1138071
Gastón Togni|868361
Santiago Dalmasso|1819599
Guido Mainero|895232
Martín Barrios|930196
Nicolás Retamar|1190103
Pablo Ferreira|1210807
Franco Minerva|1650800
Bautista Merlini|830722
Felipe Bussio|1894553
Ivan Gómez|849136
Maximiliano Amarfil|1187883
Víctor Cuesta|587148
Mateo Mendia|1537927
Ignacio Vazquez|883922
Tomás Ariel Silva|1654532
Agustín Lagos|993929
Santiago Quiros|1464535
Juan Ignacio Saborido|1104325
Fabricio López|1478394""")
add('Melgar', """Jhonny Vidales|588144
Bernardo Cuesta|339855
Matías Zegarra|2439111
Ryu Yabiku|2040146
Patricio Núnez|2044019
Jefferson Caceres|1017759
Franco Zanelatto|973650
Nicolás Quagliata|1009556
Jhamir D'Arrigo|1017760
Kevin Minda|822718
Lautaro Guzmán|960016
Cristian Bordacahar|340553
Marcos Portillo|1167858
Walter Tandazo|976932
Horacio Orzan|250017
Gian García|1649452
Abraham Aguinaga|1499414
Keith Yanez|2454299
Matías Lazo|1086284
Jesus Alcantar|1046624
Juan Escobar|805132
Nelson Cabanillas|922871
Alec Deneumostier|923740
Leonel González|365990
Ángel Obando|2439110
Ian Arrospide|2477600
Carlos Cáceda|176225
Jorge Cabezudo|975245
Ricardo Farro|34005
Facundo de la Cruz|2454298""")
add('Cienciano', """Matías Succar|927690
Carlos Garcés|906002
Didier La Torre|989240
Nadhir Colunga|1466815
Yván Rojas|1650353
Alejandro Hohberg|830663
Neri Bandiera|830746
Cristian Souza|924895
Gonzalo Aguirre|1464245
Santiago Arias|924725
Ray Sandoval|826380
Juan Romagnoli|898631
Henry Caparó|2111308
Gerson Barreto|883397
Ademar Robles|878754
Kevin Becerra|931653
Maximiliano Amondarain|333585
Marcos Martinich|932945
Carlos Cabello|883396
Claudio Núñez|923677
Sebastian Cavero|1049077
Renzo Salazar|1427486
Rotceh Aguilar|975853
Alonso Yovera|1068656
Gonzalo Falcón|805312
Ítalo Espinoza|883746
Jean Franco Roncal|2233656""")
add('Deportivo Táchira', """Adalberto Peñaranda|825775
Alex Woiski|1873211
Valentin Adamo|1086338
Rodrigo Pollero|925282
Jesús Duarte|1201065
Jose Balza|908522
Eugenio Bello|2548671
Alexander Rondón|2437585
Juan Colmenares|1835670
Alexander Rondon|2477608
Carlos Sosa|1143567
Brayan Palmezano|879539
Jeferson Caraballo|1615361
Gustavo Lozano|1503710
José Agustin Pérez|1086246
Heiderber Ramirez|1146873
Carlos Calzadilla|1017920
Oscar Hernandez|804937
Carlos Méndez|1385989
Luis Zuniga|1839932
Manuel Roa|2124953
Manuel Roa|2688815
Delvin Alfonzo|1015685
Juan David Sánchez|1967942
Edicson Tamiche|1799347
Guillermo Fratta|805244
Wilder Wilches|2189082
Franco Provenzano|1835669
Pablo Camacho|108153
Lautaro Lusnig|1119713
Adrián Montañez|1477491
Wilmer Rico|1891561
Alejandro Araque|931627
Edwin Vargas|1201064""")
add('Independiente Rivadavia', """Alex Arce|1167312
Maximiliano Salas|883933
Rodrigo Atencio|1199246
Fabrizio Sartori|2123031
Matias Reali|1182457
Victorio Ramis|856108
Luciano Sábato|2446012
Luiz Diaz|1333478
Matías Fernández|1020500
José Florentín|988619
Luis Sequeira|980759
Gonzalo Ríos|1160545
Alessandro Riep|1127516
Leonel Bucca|989867
Tomás Bottari|1092337
Luis Ángel Díaz Cuesta|1481899
Kevin Vázquez|1406468
Diego Crego|1597527
Stefano Moreyra|1086973
Diego Hernan Crego Mayans|2450941
Sheyko Studer|1018464
Alex Vigo|941093
Iván Villalba|875088
Leonard Costa|1177545
Juan Manuel Elordi|993481
Alejo Osella|1187522
Luciano Gómez|830605
Ezequiel Bonifacio|583978
Santiago Cena|2433513
Matías Salvo|2446013
Nicolás Bolcato|2338281
Ramiro Macagno|818326
Emmanuel Gómez|1086285""")
add('Macará', """Franco Posse|1650446
Nestor Caicedo|1901979
Luca Ferro|2059492
Patricio Ramos|1630797
Matias Cabeza|2118719
Agustin Campana|1111534
Jose Klinger|1201014
Federico Paz|1630786
Martin Tello|1630792
Mateo Viera|1803834
Tommy Chamba|1404583
Matías Miranda|998283
Leonar Espinoza|1630791
Gaston Blanc|1092309
Carlos Caicedo|1806862
Jose Cazares|824158
Jordán Mohor|1109882
Jean Carlos Estacio|932247
Jeison Chalá|340243
Dayer Shimpiukat Jimpikit|2477857
Bruss Coello|2679597
José Luis Marrufo|359108
Santiago Etchebarne|924763
Denilson Bolaños|984019
Luis Ayala|339961
Marlon Medranda|1020037
Juan Espinoza|2476566
Jairo Jimenez|945575
Rodrigo Rodríguez|246705
Darwin Cuero|155766
Julio Cardenas|960124""")
add('Metropolitanos', """José Riasco|1117053
Brayan Alcocer|1108678
Jesús Vargas|932444
Jeizon Ramírez|909729
Kavier Ortiz|1116667
Agustín Bianciotti|1516713
Marlon Alberto Díaz Rodríguez|2644690
Alexander Nieves|2037348
Luis Villarreal|874763
Ángelo Rivas|1865458
Juan Mancini|1108715
Nicolás Ruiz|1188873
Miku Fedor|27908
George Ayine|1138894
Saimon Ramírez|1477561
Rafael Acosta|44619
Jailerth Navarro|1807587
Rafael Sangiovani|1087012
Richard Figueroa|874765
Robert Garcés|590010
Alexis Rodriguez|1485189
Javier Gimenez|1565347
David Zalzman|359124
Christian Camarillo|1500062
Andres Ferro|1108671
Daniel Rivillo|874768
Yolfran Caricote|1188902
Angel Jaimes|1807584
Ely Valderrey|33638
Francisco Manenti|973649
Leonardo Pérez|1189880
Isaac Ramirez|1468511
Christian Camarillo|1483019
Alan Vazquez|1919718""")
add('Coquimbo Unido', """Lucas Pratto|39244
Nicolás Johansen|1643443
Luis Riveros|852143
Facundo Pons|947212
Matias Alvarado|1391939
Cristián Zavala|973986
Guido Vadalá|376740
Martín Mundaca|1834686
Benjamín Chandía|1125880
Sebastián Galani|974009
Pablo Rodríguez|2048673
Alejandro Azócar|1108027
Alejandro Camargo|805408
Dixon Pereira|1836149
Salvador Cordero|829288
Matías Zepeda|1879360
Ythans Blanco|2776713
Gino Alfaro|2797168
Renzo Nicolás Manterola Araya|2949524
Yoel Andre Rodriguez Castillo|2949525
Francisco Salinas|986548
Benjamín Gazzolo|986451
Manuel Fernández|889498
Juan Cornejo|1096735
Sebastián Cabrera|974008
Elvis Hernández|1019924
Lukas Soza|986647
Joshua Arancibia|2443004
Diego Calderón|2689366
Diego Sánchez|386218
Cristóbal Dorador|1652355
Gonzalo Flores|1119737""")
add('U. Católica (CHI)', """Fernando Zampedri|828952
Juan Francisco Rossel|1409361
Diego Valencia|906110
Nicolas Giron|2701082
Gary Medel|22975
Clemente Montes|995388
Justo Giani|932866
Matías Palavecino|973560
Jhojan Valencia|819115
Fernando Zuqui|284729
Diego Corral|1473023
Cristián Cuevas|324937
Alfred Canales|1016766
Jimmy Martínez|588796
Martín Gómez|2121648
Daniel González|986496
Eugenio Mena|117430
Sebastián Arancibia|2058867
Branco Ampuero|819088
Agustín García Basso|896806
Juan Ignacio Díaz|896624
Nicolás L'Huiller|1981780
Tomás Asta-Buruaga|386220
Bernardo Cerezo|818693
Ignacio Pérez|1482415
Agustín Farías|581774
Vicente Bernedo|1016653
Darío Melo|333403
Francisco Valdés|1482423""")
add('U. Católica (EQU)', """José Fajardo|936184
Byron Palacios|961894
Jimmy Evans|1177802
Saenddy Yánez|2179456
Azarias Londoño|1217929
Mauro Díaz|42573
Mauricio Alonso|896840
Jerónimo Cacciabue|922458
Álex Rodríguez|2372354
Emiliano Clavijo|903650
Luis Moreno|1878184
Facundo Martinez|33308
Rooney Troya|1482436
Eddy Mejía|922092
Diego Palacios|925615
Jhon Chancellor|249251
Jonnathan Mina|1019932
Gregori Anangonó|931382
José Juan Manríquez|817756
Carlos Medina|1108473
Luis Cangá|155776
Eric Valencia|2040156
Rockson Renteria|1018551
Darwin Nazareno|1185827
Marcos Sevillano|2077583
Jhostin David Mina Herrera|2937337
Johan Lara|985144
Lucas Cueva|975780
Paulo Riande|1808079
C Castillo|2937338""")
add('Montevideo City Torque', """Salomón Rodríguez|1020191
Esteban Obregón|1086964
Nahuel Da Silva|1873237
Luka Andrade|2032808
Facundo Martinez|1843826
Ramiro Lecchini|2450939
Ignacio Molina Cabrera|2211697
Yonatan Muñoz|1951615
Nahuel Munoz|2484608
Gonzalo Montes|925198
Franco Pizzichillo|358640
Pablo Siles|931631
Diogo Guzmán|1627948
Juan Quintana|1019570
Lucas Duré|2001418
Sebastián Cáceres|1083276
Santiago Zampieri|2050770
Brian Gutierrez|2551058
Eduardo Agüero|1177665
Gary Kagelmacher|55133
Kevin Silva|1117067
Ezequiel Busquets|937257
Facundo Silvera|924737
Martín Bonjour|224536
José Tarán|2001417
Nicolás Pérez|2442987
Nahuel Leivas|1981461
Valentino Wurth|2288841
Jean Lopez|2456782
Franco Torgnascioli|246155
Gastón Rodríguez|385886""")
add('Carabobo', """Eric Ramírez|877427
Bryan Castillo|985007
Exon Arzú|1383990
Loureins Martínez|1471475
Joshuan Berríos|1800136
Adrián El Charani|1188888
Sebastián Calabrese|2087679
Sebastián Calabrese|1884000
Darwin Machís|252863
Edson Castillo|975962
Maurice Cova|147347
Yohandry Orozco|34201
Sebastián Mendoza|1838972
Matías Núñez|1065968
Juan Camilo Pérez|1202132
Franner López|1471473
Dimas Meza|872983
Angelo Lucena|1188859
Abraham Bahachille|1109588
Ezequiel Crespo|1947245
José Padrón|975889
Alexander González|108152
Jonathan Bilbao|973653
Jean Fuentes|846802
Ezequiel Neira|1018393
Leonardo Aponte|893687
Abraham Bahachille|1108668
Marcel Guaramato|385664
Franyer Oliveros|1471474
José Durán|2463496
Miguel Silva|1108725
Diego Gil|1218676
Keiber Roa|1188968""")
add('Deportivo La Guaira', """Flabian Londoño|1116627
Maiken González|1482450
Manuel Sulbarán|1103946
José Alí Meza|249595
Anthony Uribe|133991
Gabriel Vargas|930178
Jose angel Betancourt Rodriguez|2937333
Carlos Faya|1014430
Jesús González|2119301
José Correa|1482468
Juan Sebastian Zeballos|1653138
Juan Herrera|1174974
Helzon Pomozy|2082484
Juan Castellanos|312212
Rommell Ibarra|946479
Juan Perdomo|985017
Cesar Da Silva|1188913
Miguel González|1477554
Maike Villero|1516338
Clyde Nick Garcia Segura|1122800
Carlos Rojas|1117001
Nelson Hernández|923605
Carlos Rivero|163149
Guillermo Ortíz|250001
Luis Pena|1018944
Matías Orihuela|584422
Tobias Quiroz|2110343
Genderson Ascanio|2029292
Ricardo Villanueva|2884218
Cristopher Varela|868776
Jorge Sánchez|1484117""")
add('Guaraní', """Jorge Recalde|312820
Fernando Fernández|384808
Juan Manuel García|830755
Robert Santa Cruz|126594
Patricio Coronel|1612430
Victor Céspedes|1046494
Thiago Romero|2550508
Nelson Romero|2277787
Elder Alfonzo|2469921
Josue Centurion|2469929
Bruno Marcelo Diaz Macedo|2040189
Ricardo Quinonez|1065609
Carlos Arrua|975210
Diego Fernández|991698
Maximiliano Añasco|1466258
Giovanni Gómez|2189053
Patricio Tanda|1067814
Matías López|1410404
Luis Martinez|1066599
Lucas Romanach|2469938
Jesús Llano|1011075
Martín Maldonado|2452289
Tadeo Sanabria|2469944
Lucas Doria|2548396
Matias Lopez|1410401
Jhonatan Benitez|2040194
Ricardo Adrián Quiñónez López|2180936
Armando Méndez|941403
Thiago Servin|1104176
Imanol Segovia|1067806
Alcides Barbotte|1065580
Jonathan Espínola|1126968
Paul Riveros|1462640
Miguel Jacquet|385746""")
add('Palestino', """Nelson Da Silva|883928
Ronnie Fernández|805150
Gonzalo Tapia|1125923
Albert Gomez|2456021
Dilan Salgado|1386875
Joe Abrigo|868786
César Munder|931341
Bryan Carrasco|230054
Ian Alegría|1985127
Sebastián Gallegos|116096
Marcelo Eggel|1191418
Martín Araya|1464930
Francisco Montes|1797930
Jonathan Benítez|819017
Dylan Glaby|981333
Nicolás Meza|1064150
Ariel Martínez|868785
Nicolas|1066770
Ian Garguez|1797934
Enzo Roco|105971
Simón Pinto|1872532
Jason León|1017320
Vicente Espinoza|1464931
Antonio Ceza|1116992
Dilan Zúñiga|339711
José Bizama|805305
Fernando Meza|33943
Antonio Ceza|1119240
Gaspar Ruz|2456022
Sebastián Pérez|842274
Sebastián Salas|1197497""")
add('Caracas', """Jeriel De Santis|944825
Alejandro Villareal|1385939
Juan Uribe|2077084
Lucciano Reinoso|1482454
Charly Vegas|1653773
Sebastián González|2455933
José Rondón|1842449
Chris Martinez|1911797
Mauricio Márquez|1017454
Rodhier Lezama|1836764
Miguel Vegas|1482447
Wilfred Correa Sanmartín|2642172
Christian Larotonda|1016028
Irving Gudiño|1021122
Angel Figueroa|2037812
Michael Covea|789473
Robert Hernández|308606
Luis Maestre|1475085
Christian Adan Larotonda Adan|1109585
Daniel Padilla|1475070
Irving Gudino|1096797
Luigi Pagano|1892184
Francisco La Mantía|882902
Eduardo Fereira|879459
Jesus Yendis|926538
Jesús Quintero|1117050
Aytor Herrera|1957604
Nicolás Vaquer|1125078
Angel Santiago Lopez Zuluaga|2677459
Frankarlos Benítez|1103949
Juan Vegas|1199274""")
add('Mirassol', """André Luis|904297
Bruno Santos|1105781
Alesson|871015
Carlos Eduardo|795295
Zé Roberto|842076
Edson Carioca|1048612
Eduardo|76507
Japa|1459623
Chico|880132
Negueba|872007
Gustavo Silva|863283
Denilson|1175760
Shaylon|874723
Neto Moura|559034
José Aldo|988851
Fernandinho|871219
Wallisson Luiz|922601
Gustavo Cazonatti|892073
Luiz Filipe|1090716
Reinaldo|243109
Victor Luis|252781
Lucas Oliveira|867907
Igor Formiga|1009030
Willian Machado|925871
João Victor|863297
Gabriel Knesowitsch|1465498
Daniel Borges|794874
Elias|981812
Walter|329055
Alex Muralha|340113
Thomazella|870929
Georgemy|329225""")
add('Audax Italiano', """Damián Pizarro|1177565
Diego Coelho|875274
Franco Troyansky|859990
Giovani Chiaverano|1485094
Michael Vadulli|912067
Favian Loyola|1440662
César Pinares|818974
Ariel Uribe|965719
Mario Sandoval|1920586
Bryan Soto|986464
Federico Mateos|986532
Rodrigo Cabral|997539
Paolo Guajardo|1114520
Vicente Zenteno|2456839
Marco Collao|942156
Nicolás Orellana|790015
Oliver Rojas|906112
Nicolás Aedo|1083863
Felipe Salomoni|1138070
Martín Jiménez|1997135
Enzo Ferrario|981010
Raimundo Rebolledo|804983
Marcelo Ortíz|895340
Diego Monreal|1473443
Cristóbal Muñoz|975878
Tomás Cayuqueo|2456841
Martin Huaman|2937452
Tomás Ahumada|975882
Pedro Garrido|1106832""")
add("O'Higgins", """Walter Bou|558816
Arnaldo Castillo|849177
Thiago Vecino|923802
Rodrigo Godoy|2038202
David Fernández|1516627
Esteban Moreira|1022946
Javier Gutiérrez|2057390
Renato Ramírez|2057339
Felipe Olivares|2411273
Tomás Avilés|1411695
Bastián Yáñez|942415
Felipe Ogaz|1177211
Bryan Rabello|126376
Santiago Toloza|1018410
‪Ignacio Schor|1092305
Juan Leiva|844183
Martín Maturana|1411686
Gabriel Pinto|1798259
Joaquín Tapia|1798260
Máximo Zúñiga|1997151
Gustavo Ávila|2057399
Felipe Faúndez|1482408
Luis Pavez Muñoz|339699
Nicolás Garrido|1002945
José Movillo|2038201
Benjamín Rojas|985004
Miguel Brizuela|990283
Cristian Morales|1482396
Alan Robledo|892450
Leandro Díaz|975291
Ricardo Guzmán|2080816
Ángel Solís|2057355
Benjamín Zamorano|2057371
Maximiliano Lira|2732254""")
add('Puerto Cabello', """Andrés Ponce|785973
Jose Hernandez Chavez|975888
Edwuin Pernía|830411
Robinson Flores|1108729
Diego Osorio|1653835
Wilmar González|1188912
David Rodríguez|2483668
Júnior Moreno|312026
Gustavo Gonzalez|805045
Daniel Saggiomo|590042
Jean Castillo|1106578
Pablo Lima|339643
Gerardo Padrón|1475060
Jhon Marchán|1016015
Jayson Martínez|1483013
Musa Isah|1112674
Harrison Contreras|880192
Jesus Mejia Cantillo|1475083
Jhon Marchan|1049147
Robinson Daniel Flores Barrios|1109589
Santiago Santeliz|2167769
Roberto Rosales|41334
Jiovany Ramos|1006509
Sema Velázquez|838389
Luis Casiani|1018903
Gerónimo Bortagaray|979824
Jefre Vargas|312214
Geremías Meléndez|938583
Heiber Linares|1475082
Fabricio Baptista|2348127
Wilker Teran|590460
Joel Graterol|876415
Luis Romero|790792
Eduardo Herrera|825692""")
add('Liverpool (URU)', """Renzo Machado|1467136
Rubén Bentancourt|587694
Facundo Barceló|848010
Emiliano Domínguez|1894388
Vicenzo Macchia|2908178
Federico Martínez|877402
Thiago Brizuela|2311172
Diego Zabala|833435
Ramiro Matias Degregorio|1489956
Nicolás Garayalde|1017450
Rafael Haller|1177801
Kevin Lewis|928951
Matías Mir|1112871
Lucas Acosta|1177674
Santiago Milano|1116675
Gonzalo de Mello|2040586
Ezequiel Olivera|1468141
Pablo Barreiro Rodríguez|2549888
Joaquin Pintos|2802935
Diego Romero|1098273
Santiago Strasorier|2044382
Enzo Castillo|1468187
Santiago Laquidaín|1102827
Agustín Cayetano|1123249
Facundo Perdomo|895648
Jean Rosso|924891
Martín Campaña|243045
Mathias Bernatene|1116594""")
add('Bucaramanga', """Luciano Pons|940264
Brandon Caicedo|981027
Emerson Batalla|1022945
Víctor Cantillo|355802
Fabián Sambueza|789379
Leonardo Flores|874451
Kevin Londoño|1104827
Felix Charrupí|972825
Fredy Salazar|822092
Fabry Castro|339719
Juan Mosquera|1174008
Aldair Zárate|1174928
Nilzo Ramírez|1831399
Sebastian Ramirez Estrada|107238
Jhon Ordonez|2677502
Freddy Hinestroza|249075
José Ortiz|905614
Martín Rea|931630
José García|1175766
Aldair Gutiérrez|857498
Carlos Romaña|933442
Nilson Castrillón|833742
Omar Albornoz|805030
Keyson Quinto|2602774
Emmanuel Valencia|2604415
Cristopher Fiermarín|881111
Diego Novoa|248983
Luis Vásquez|796510
Luis Matheus|2231171
Andrés Gómez|2879688""")
add('Deportivo Cuenca', """Matías Klimowicz|1923383
Jorge Ordóñez|869786
Germán Rivero|925013
Cristhian Benalcazar|2110388
Mathías Solís|1145374
David González|1523448
Romario Ibarra|1197046
Lucas Mancinelli|174935
Bryan García|1065584
Melvin Diaz|1069637
Mateo Maccari|1087050
Jeremy Chacon|1804614
Edison Vega|832468
Jeremy Mejia|1901343
Carlos Arboleda|909664
David Noboa|588596
Marcel Alessandro Jimenez Tualongo|2531347
Marcel Jiménez|2689355
Jostin Solis|2719871
Yeltzin Erique|1438529
Gian Nardelli|1084966
Santiago Postel|1798790
Patricio Boolsen|1092329
Marcos Andrés López|846671
Mateo Piedra|988255
Eddie Guevara|827127
Felix Anguisaca|1630822
Ignacio Mosquera|1104157
Ariel Mosquera|1136104
Facundo Ferrero|895318
Ethan Minda|1126219
Josué Méndez|1482429""")
add('Boston River', """Rodrigo Piñeiro|924872
Nicolás Siri|1067571
Felipe Avenatti|308058
Francisco Bonfiglio|1214434
Facundo Rodríguez|846292
Leonardo Suárez|358942
Gastón Ramírez|135590
Rodrigo Saravia|1112862
Facundo Valdéz|2488091
Facundo Muñoa|1465883
Yair González|1020520
Agustín Amado|1127372
Leandro Suhr|976180
Marco Oroná|1893798
Facundo Agustin Aristegui Lemos|2652133
Lautaro Vazquez|2216426
Franco Pérez|1020190
Kevin Rodríguez|2087135
Ignacio Fernandez|2082079
Fredy Martínez|1067570
Mateo Rivero|1485243
Jairo O'Neil|1112897
Martín González|924890
Marco Mancebo|973747
Facundo Saravia|1199072
Agustín Aguirre|2072536
Juan Acosta|976166
Bruno Antúnez|1183697
Juan Ignacio González|846754""")
add('Monagas', """Fernando Basante|1464257
Leandro Rodriguez|1477506
Edder Farías|311764
Antonio Romero|825700
Rafael Arace|834271
Henrry Diaz|1994201
Luis Daniel González|133987
John Mancilla|2041216
Andrés Romero|1185150
Bryan Urueña|830014
Felipe Jaramillo|924429
Jean Colorado|985106
Santiago Natera|1477512
Saul Herrera|2223283
Cristian Ramírez|1188860
Edgar Carrión|1185152
Saúl Asibe|1485312
Dhylan Castillo|1188922
Edgar Leonardo Carrion Dorta|1186349
Marcos Maitan|1994200
Ricardo Rincones|2082404
Dioner Fuentes|2082476
Jesús Paz|1188951
Yulwuis Perez|1485313
Elvis Perlaza|285361
Facundo Queiroz Martinez|981590
Alexis Rodas|932098
Nicolas Henry|941498
Kevin De la Hoz|846335
Thomas Riveros|1188918
Eduardo Lima|176375""")
add('Juventud de Las Piedras', """Gastón Pereiro|311396
Fernando Mimbacas|1472602
Agustín Rodríguez|1108468
Agustín Alaniz|1468045
Bruno Larregui|2039906
Alejo Cruz|1086925
Bruno Arady|1643441
Rodrigo Chagas|1128907
Leonel Roldán|1201404
Pablo Lago|2054052
Emanuel Cecchini|581618
Ramiro Peralta|1117098
Mirko Díaz|2192265
Juan Boselli|1125887
Gonzalo Gomez|2441977
Facundo Perez|1924603
Martín Cáceres|28186
Emmanuel Más|249271
Federico Barrandeguy|789946
Patricio Pernicone|1086288
Kevin Rolón|1101713
Angel Morosini|2458812
Renzo Rabino|925076
Ignacio Mujica|2176192
Franco Risso|1116630
Agustin Perez|2040047
Mauricio Rodriguez|2446078
Sebastián Sosa|129165
Fabrizio Correa|1018568
Nicolas Ruotola|2039901""")
add('Cobresal', """Steffan Pino|937101
Renato Huerta|1411683
Franco Frías|1086986
Julián Brea|974736
Martín Espinoza|2477760
Sergio Carrasco|1872533
Matias Sepulveda|1835784
Benjamín Ramírez|1835778
Benjamin Moreno|1835777
Francisco Moreno|2477847
César Yanis|1021117
Janpol Morales|905554
Bryan Carvallo|790000
Felipe Villagrán|846140
Esteban Valencia|962847
Juan Fuentes|385990
Benjamín Valenzuela|1973053
Benjamín Villarroel|2411247
Matias Contreras|2579929
Aaron Astudillo|1016643
Victor Manuel Campos Mella|2433954
Antonio Castillo|987924
Guillermo Pacheco|818865
Franco Bechtholdt|889519
José Tiznado|986622
Rodrigo Sandoval|1014802
Christian Moreno|832663
Alejandro Santander|995285
Matías Olguín|988001
Camilo Sepúlveda|2411245""")
add('Deportivo Garcilaso', """Fernando Pacheco|874987
Facundo Castelli|895229
Christopher Olivares|892669
Lucas Ríos|1095007
Bryan Yupanqui|2439097
Beto Da Silva|974136
Francisco Arancibia|385894
Kevin Sandoval|883296
Carlos Ramos|1009256
Agustín González|924762
Adrián Ascues|1065267
Claudio Torrejón|842529
Sharif Ramírez|1069367
Joao Mendoza|2045732
Cesar Manuel Flores|2652217
Agustin Gomez|873645
Erick Canales|1018233
Jefferson Portales|924787
Xavi Moreno|1107919
Aldair Salazar|883343
Anthony Rosell|873703
Samir Villacorta|1466531
Patrick Zubczuk|846373
Juniors Barbieri|846706
Mallki Marmanillo|1649871
Gustavo Concha|2458463""")
add('Deportivo Riestra', """Tomás Gonzalez|1187055
Miguel Agustín Graneros|1096363
Alexander Díaz|951244
Nicolás Benegas|838770
Mauro Smarra|1513683
Ángel Stringa|1182399
Fabricio Ariel Ventresca|2660879
Milton Celiz|275789
Antony Alonso|1094187
Nicolas Watson|994455
Gabriel Obredor|1654117
Thiago Lauro|1823620
Braian Sánchez|899292
Gonzalo Flores|974690
Yonatan Goitia|895924
Pablo Monje|1190295
Ángel Almada|1180582
Gonzalo Bravo|850924
Carlos Quintana|33202
Ignacio Gariglio|1087004
Yeison Murillo|896740
Mariano Bracamonte|951068
Facundo Miño|1110285
Pedro Ramírez|1065971
Juan Randazzo|340445
Cristian Paz|789369
Nicolás Sansotre|897088
Rodrigo Gallo|1003722
Eric Tovo|992958
Ignacio Arce|896998
Marino Arzamendia|870122
Iván López|897121""")
add('Barracas Central', """Norberto Briasco|848619
Gonzalo Morales|1410399
Nicolás Orsini|347744
Facundo Bruera|933164
Wilfredo Rivera|1046130
Jhonatan Candia|877628
Enzo Taborda|2036964
Lucas Gamba|789445
Juan Ignacio Barbieri|989996
Gonzalo Maroni|840510
Rodrigo Insúa|1020511
Tomás Porra|1106548
Esteban Rolón|816808
Rodrigo Bogarín|790065
Iván Tapia|992084
Yeison Gordillo|285429
Tomas Lavezzi|2150887
Manuel Duarte|1117075
Ivan Guaraz|2016275
Maximiliano Puig|1118095
Dardo Miloc|122713
Carlos Arce|992061
Kevin Jappert|1218007
Gastón Campi|351824
Yonatthan Rak|841881
Fernando Tobio|80918
Nicolás Demartini|895365
Damián Martínez|38106
Elías Pereyra|922450
Nicolas Capraro|1190570
Rafael Barrios|584038
Juan Espínola|805426
Marcelo Agustín Miño|875438
Juan Insúa|2050144""")
add('Orense', """Miguel Parrales|340247
Michael Bermúdez|1475155
Agustin Herrera|1108656
Jhon Valencia|1106572
Wilson Chuchuca|1521968
Luis Garces|2489999
Ángel Mena|52061
Erick Zambrano|1517847
Valentín Burgoa|922466
Erick Plúas|1134650
Renny Jaramillo|588640
Nixon Molina|1015290
Gonzalo Martin Rostagno|1836801
Cristhian Ortiz|2140152
Gonzalo Rostagno|2046427
David Alejandro Quintero Culma|2083367
Carlos Barrio|2511271
Carlos Barrio|2732302
Óscar Quiñónez|1495929
Gabriel Achilier|37047
Beder Caicedo|875822
Stéfano Callegari|901024
Pedro Velasco|146300
Alan Lorenzo|896790
Bryan Viñán|964923
Sixto Mina|975707
Steven Quiñónez|1133763
Bryan Quinonez|1194015
Rolando Silva|1020039
Jordy Ortiz|1201013""")
add('Libertad (EQU)', """Gabriel Cortez|1090134
Antony Chére|1799598
Hancel Batalla|873887
Dany Coronel|1475219
Adrian Batioja|2477624
Sander Antonio Bueno Quiñónez|2644837
Cristhian Andres Ramirez Angulo|2604081
Vilington Branda|1190984
Carlos Orejuela|1049140
Cristhian Valencia|1105365
Xavier Pineda|1017436
Jawer Guisamano|1901342
Jostin Bravo|2035970
Johan Estacio|2465070
Enrique Rafael Caicedo Borja|2488151
Edu Pineda|1020040
Sander Bueno|2114554
Jackson Rodríguez|1018168
Orlin Quinonez|922739
Bryan Caicedo|980477
Elvis Patta|588628
Yerman Quinonez|1475158
Rodrigo Morinigo|1197704
Carlos Gruezo|1128763
Manuel Lucas|873731
Stick Castro|1004188
Cristhian Ramírez|2756177
David Cabezas|886492
Ariel Bao|1482421""")
add('Cusco', """Facundo Callejo|325609
Juan Tévez|923196
Joel Herrera|1477145
Nicolás Silva|830880
Miguel Silveira|984613
Iván Colman|829029
José Miguel Manzaneda|339475
Diego Soto|980141
Jean Carlos Montaño|905565
Lucas Colitto|586956
Jose Ali|2456723
Oswaldo Valenzuela|973566
Miguel Aucca|846751
Carlo Diez|831183
Sergio Quillahuaman|2290362
Ricardo Lagos|973682
Aldair Fuentes|876927
Alex Miguel Custodio|1464243
Gu-rum Choi|931788
Marlon Ruidías|1016982
Alvaro Ampuero|175977
José Zevallos|942164
Carlos Gamarra|976931
Pedro Diaz|973678
Andy Vidal|312282
Alessandro Cavagna|1388955
Rodolfo Anderson|932925""")
