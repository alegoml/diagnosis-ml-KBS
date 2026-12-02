# Doctor ML: guia viva per entendre el projecte

> Responsable: Bernie. Redactada amb ajuda de Codex a petició seva.
> Última actualització: 2 de desembre de 2026.
> Aquesta guia està en català per petició expressa de Bernie. La seva revisió continua oberta.

## Com utilitzarem aquest document

Aquest és el document que anirem ampliant i corregint quan avancem o quan apareguin
dubtes. **Mantindrem aquest mateix fitxer**, sense crear una guia nova per cada tasca.
L'objectiu és que puguis explicar què fa el projecte, què hem programat i per què.

Quan completem un bloc, actualitzarem el seu estat, explicarem els conceptes nous i
afegirem un exemple si ajuda. Si una explicació queda antiga, la corregirem aquí.
Les comprovacions i els resultats portaran context perquè no es confonguin amb promeses.

Aquesta guia i el [journal del sprint](../journal/2026-12-01-bernie-final-sprint.md)
tenen funcions diferents:

- **Guia:** entendre el projecte i l'estat actual, amb explicacions en català.
- **Journal:** deixar constància del que es va fer, les comprovacions, els problemes
  i l'ús d'IA, en anglès, per preparar l'informe i documentar les contribucions.
- **Decisions:** explicar les alternatives i el motiu d'una elecció concreta.

La guia no substitueix els [contractes](../contracts.md), les decisions de l'equip ni
l'enunciat oficial. Si hi ha discrepàncies, les assenyalarem; no canviarem els acords
només reescrivint aquesta explicació.

## 1. Què volem construir i per què

Doctor ML és un **sistema expert basat en regles** que revisa possibles problemes en
models de machine learning. Pots imaginar-lo com una revisió tècnica: li expliques
com has entrenat i avaluat el model, i busca indicis que els resultats poden enganyar.
El qüestionari actual està orientat a classificació amb dues classes.

Un diagnòstic hauria d'explicar quin problema sospitem, amb quina certesa, com es pot
corregir, quines dades han portat a la conclusió i quina font dona suport a la regla.
No n'hi ha prou a mostrar una etiqueta: volem que l'usuari pugui seguir el raonament.

**Doctor ML no és un model que aprèn dels exemples.** El seu coneixement s'escriu en
regles. Els models de machine learning són allò que revisem, no el mecanisme amb què
Doctor ML pren decisions. En l'abast actual introduïm informació manualment: encara
no carreguem un model entrenat perquè el programa n'extregui automàticament les dades.

Treballem amb tres famílies de problemes:

| Família | Explicació | Exemple intuïtiu |
|---|---|---|
| Overfitting o sobreajustament | El model s'adapta massa als exemples d'entrenament i generalitza pitjor. | Sap resoldre els exercicis que ha practicat, però falla amb els nous. |
| Mètriques enganyoses | La puntuació escollida pot donar una impressió massa bona o incompleta. | Un 95% d'encerts pot ser trivial si el 95% dels casos són d'una mateixa classe. |
| Data leakage o filtració d'informació | En la preparació o entrenament entra informació que hauria de quedar reservada per a l'avaluació. | Preparar un examen havent vist informació de les respostes. |

La pregunta de recerca és si un sistema expert pot ser útil per detectar aquestes
situacions i explicar-les. No hem de demostrar a qualsevol preu que funciona:
trobar limitacions o resultats insuficients també és una conclusió vàlida.

## 2. On som ara

**Actualització després de `bc3d1eb`:** ja hem rebut la web renovada, amb preguntes
pas a pas, graf interactiu i informes PDF. Passen **291 tests** i una comprovació
addicional de les 13 preguntes amb el motor real, sense simulacions. Bernie confirma
que l'Alex ha completat les revisions pendents; les referències històriques a revisions
pendents descriuen el moment anterior. No consta encara la revisió humana de l'anàlisi.

La web local funciona a [Doctor ML](http://127.0.0.1:8501). L'eina no ha pogut completar
l'obertura a l'Edge perquè ha caducat l'aprovació de control de l'ordinador; per tant,
no donem per feta una inspecció visual. La consulta automatitzada sí que ha arribat
al diagnòstic i ha permès iniciar una consulta nova sense errors.

Estat comprovat al repositori local després del pull del motor de l'Alex del 2 de desembre:

| Peça | Estat | Què significa |
|---|---|---|
| Entorn de desenvolupament | Preparat | Python, projecte i eines de test disponibles a `.venv`. |
| Base de coneixement | 34 fets i 19 regles declarats | El coneixement ja està escrit en JSON; això sol no l'executa. |
| Carregador, `loader.py` | Implementat i amb tests | Llegeix els JSON i comprova les condicions del contracte que implementa. |
| Fets calculats, `computed.py` | Implementats i amb tests | Prepara les dues restes que necessiten les regles. |
| Motor, `engine.py` | Implementat per l'Alex i amb tests | Bernie confirma que l'Alex ha completat les revisions pendents. |
| Terminal, `cli.py` | Implementada per en Joel | Pregunta, valida dades i prepara la presentació dels resultats. Avisa si el motor no està disponible. |
| Web, `web.py` | Incorporada des del treball d'en Joel | Streamlit ja és una dependència del projecte des del commit `bb58cfd` de l'Alex. |
| Protocol d'avaluació | Implementat i documentat | Configuració i funcions per comptar deteccions i comprovar objectius. |
| Programa d'avaluació, `run_evaluation.py` | Executat amb el motor real en els quatre modes | Ja ha generat els informes dels 46 pacients. |
| Pacients del benchmark | 46 casos en les tres famílies, revisats per Bernie | 15 d'overfitting, 15 de leakage i 16 de mètriques. Avaluació ja executada i preservada. |
| Resultats experimentals | Primera execució i anàlisi fetes | Mode complet: Q1 84,38%, Q2 4,55%; compleix els objectius globals. La interpretació està pendent de revisió humana. |

**L'avaluador ja ha executat el motor real amb els pacients.** Encara falta comprovar
la inspecció visual de les interfícies; la consulta web automatitzada ja passa. Els resultats
del benchmark són diferents dels 280 tests del codi: l'apartat 9 explica els dos tipus
de comprovació i els errors que hem observat.

El [pla](../plan.md) encara conserva referències a «només terminal» i llindars pendents.
La [decisió de Streamlit](../decisions/2026-12-01-streamlit-interface.md) i el
[protocol d'avaluació](../decisions/2026-12-01-evaluation-protocol.md) documenten els
canvis posteriors. El pla és responsabilitat de l'Alex; aquesta guia no el modifica.

## 3. Com encaixen les peces

El flux previst d'una consulta és:

```text
L'usuari respon el qüestionari de terminal o web
    ↓
La interfície valida les respostes i crea els fets d'entrada
    ↓
computed.py afegeix els fets que es poden calcular
    ↓
engine.py aplica les regles que ha carregat loader.py
    ↓
La interfície mostra diagnòstics, CF, solucions, fonts i traça
```

Un **contracte** és l'acord sobre la forma de les dades que s'intercanvien les peces.
És com acordar la forma d'un endoll: cadascú pot construir la seva part sabent com
connectarà amb les altres. Per exemple, un fet porta `value` i `cf`; si cada mòdul
inventés noms diferents, no encaixarien.

| Fitxer | Funció | Per què està separat |
|---|---|---|
| [`facts.json`](../../src/doctor_ml/knowledge_base/facts.json) | Declara els noms i tipus dels fets, les preguntes i informació dels diagnòstics. | Tothom comparteix el mateix vocabulari. No conté les respostes d'una consulta concreta. |
| [`rules/`](../../src/doctor_ml/knowledge_base/rules/) | Guarda les regles de les tres famílies. | Es pot editar el coneixement sense reescriure el motor, dins del format admès. |
| [`loader.py`](../../src/doctor_ml/loader.py) | Llegeix i comprova els fitxers. | Detecta errors del coneixement abans d'intentar utilitzar-lo. |
| [`computed.py`](../../src/doctor_ml/computed.py) | Calcula diferències entre dades conegudes. | Les regles comparen un fet amb un valor; no fan aquestes restes. |
| [`engine.py`](../../src/doctor_ml/engine.py) | Aplica regles i registra el raonament. | El mateix motor serveix per a terminal, web i avaluació. |
| [`cli.py`](../../src/doctor_ml/cli.py) i [`web.py`](../../src/doctor_ml/web.py) | Interacció amb l'usuari. | Canviar la presentació no hauria de canviar el coneixement. |
| [`evaluation/protocol.py`](../../evaluation/protocol.py) | Aplica els criteris per comptar i valorar resultats. | La manera d'avaluar el sistema queda separada de com diagnostica. |
| [`evaluation/run_evaluation.py`](../../evaluation/run_evaluation.py) | Recorre els casos, crida el motor en quatre modes i prepara els informes. | Automatitza el mateix procediment per a totes les configuracions. |

## 4. Fets, regles, diagnòstics i traça

Un **fet** és una dada que el sistema pot conèixer. Hi ha quatre tipus:

| Tipus | D'on surt | Exemple |
|---|---|---|
| `input` | Resposta de l'usuari | Puntuació d'entrenament. |
| `computed` | Càlcul amb altres dades | Diferència entre dues puntuacions. |
| `intermediate` | Conclusió d'una regla que pot alimentar-ne una altra | «Hi ha una diferència gran». |
| `diagnosis` | Conclusió que volem mostrar com a possible problema | «Overfitting». |

Una **regla** expressa «si es compleixen aquestes condicions, aleshores conclou aquest
fet amb aquesta certesa». En el format actual les condicions d'una regla s'han de
complir totes. Una condició amb un fet desconegut no es pot donar per complerta.

Exemple del disseny actual, explicat sense executar el motor:

```text
train_score = 0.95 i test_score = 0.80
    → computed.py calcula train_test_gap = 0.15
    → OVF-01: si el gap és almenys 0.10, conclou large_generalization_gap
    → OVF-02: si hi ha aquest fet intermedi, conclou overfitting
```

Això és **encadenament cap endavant**: comencem amb les dades i produïm conclusions
que poden activar noves regles. El motor rebut de l'Alex implementa aquest procés.
El llindar `0.10` és una elecció del projecte; no és una llei universal sobre overfitting.

La **traça** és el registre dels passos: quina regla s'ha activat, quins fets ha
utilitzat i quina certesa ha produït. Serveix per respondre «com has arribat aquí?».

Les regles també guarden `source`, `justification` i `design_choices`: respectivament,
la font, l'explicació del vincle entre símptoma i conclusió, i les decisions que hem
pres nosaltres. Això evita atribuir a un article un número que ha escollit l'equip.

## 5. Les puntuacions, amb un únic exemple

Imaginem un model que classifica correus com a normals o spam. En aquest exemple
la mètrica és **accuracy**, la proporció d'encerts. Escrivim `0.80` per representar 80%.

| Nom | Què representa | Exemple |
|---|---|---|
| `train_score` | Puntuació amb les dades utilitzades per entrenar. | `0.95`: encerta el 95% d'aquests exemples. |
| `test_score` | Puntuació que comunica l'usuari per avaluar el model, amb la mateixa mètrica. | `0.80`: encerta el 80% dels casos de l'avaluació indicada. |
| `reported_score_origin` | D'on surt realment aquesta puntuació comunicada. | `held_out_test` indica un conjunt de test reservat. |
| `main_metric` | Quina mètrica s'ha fet servir. | `accuracy` en aquest exemple; també es poden indicar altres mètriques. |
| `majority_class_ratio` | Proporció de casos de la classe més freqüent. | `0.70`: el 70% dels correus són normals. No és la puntuació del model. |

En una avaluació correcta amb test reservat, els exemples de test no s'han utilitzat
per entrenar ni triar el model. Però el nom `test_score` no garanteix que l'usuari ho
hagi fet bé: per això preguntem `reported_score_origin` i altres pràctiques.

Si una persona memoritza exercicis, pot obtenir bona nota amb els coneguts i pitjor
nota amb els nous. Aquesta analogia explica per què ens interessa comparar les
puntuacions. Una diferència és un indici; també pot tenir altres causes.

### Les dues dades que calculem

```text
train_test_gap = train_score − test_score
               = 0.95 − 0.80 = 0.15
```

La puntuació baixa **15 punts percentuals**. No ho confonguis amb una baixada relativa
del 15%: aquí estem restant dues proporcions.

La **baseline** és una referència senzilla. Si el 70% dels correus són normals,
respondre sempre «normal» ja donaria un 70% d'encerts sobre aquella distribució.

```text
accuracy_over_baseline = test_score − majority_class_ratio
                       = 0.80 − 0.70 = 0.10
```

El model supera aquesta referència en 10 punts percentuals. Una puntuació aparentment
bona s'entén millor si sabem quant millora respecte a una estratègia trivial.

Aquesta interpretació només té sentit si la puntuació és accuracy i la proporció de
classe és representativa dels casos que estem comparant. `computed.py` fa la resta
quan té els dos números; la regla MET-05 comprova `main_metric == "accuracy"` abans
d'utilitzar-la. El mòdul de càlcul no decideix per si sol si el resultat és preocupant.

## 6. El CF no és la puntuació del model

El **factor de certesa**, abreujat `cf`, expressa el suport assignat a un fet o una
conclusió dins del nostre sistema. No és automàticament una probabilitat calibrada.

```python
"test_score": {"value": 0.80, "cf": 1.0}
```

Això significa «la puntuació comunicada és 0.80 i tractem aquest valor com a conegut
amb certesa». **No significa que el model encerti el 100%.**

Cal distingir tres usos:

- **CF d'un fet d'entrada:** confiança amb què es proporciona la dada.
- **CF d'una regla:** força que assignem al vincle entre condicions i conclusió.
- **CF d'una conclusió:** suport que calcula el motor combinant els anteriors.

El criteri del projecte assigna CF a les regles segons l'evidència de la font i
l'especificitat del símptoma. És un criteri de disseny documentat, no una calibració
obtinguda amb dades. Vegeu la [decisió del criteri de CF](../decisions/2026-12-01-certainty-factor-criterion.md).

Per a les nostres restes fem servir el **mínim dels CF d'entrada**. Si els dos valors
tenen CF `1.0` i `0.6`, el resultat conserva `0.6`: la resta no elimina la incertesa
d'un dels seus ingredients. És la convenció acordada al sprint, no una fórmula
estadística d'errors de mesura.

El motor també fa operacions amb CF: pren el mínim de les premisses,
el multiplica pel CF de la regla i combina suports a una mateixa conclusió segons
el contracte. No cal confondre aquestes operacions amb la resta de puntuacions.

## 7. Pas 1: què hem programat a `computed.py`

Una **funció** és un bloc de codi al qual donem una entrada i que ens retorna un resultat.
La nostra es diu `compute_facts`. Rep un **diccionari** (`dict`): una estructura de
Python que associa noms amb valors, com una agenda associa noms amb telèfons.

Exemple de les dades d'entrada:

```python
facts = {
    "train_score": {"value": 0.95, "cf": 1.0},
    "test_score": {"value": 0.80, "cf": 1.0},
    "majority_class_ratio": {"value": 0.70, "cf": 1.0},
}
```

La funció retorna un nou diccionari amb aquestes dades i els dos càlculs afegits:

```python
"train_test_gap": {"value": 0.15, "cf": 1.0}
"accuracy_over_baseline": {"value": 0.10, "cf": 1.0}
```

El fragment anterior mostra les dues entrades afegides, no un programa complet.

### Com es llegeixen les instruccions

| Instrucció | Què fa | Objectiu |
|---|---|---|
| `def compute_facts(facts: dict) -> dict:` | Defineix la funció i indica els tipus esperats d'entrada i sortida. | Deixar clar com s'utilitza; les anotacions no validen les dades per si soles. |
| `result = facts.copy()` | Crea una còpia del diccionari exterior. | Afegir càlculs sense modificar l'entrada durant aquesta funció. |
| `if "train_score" in facts and "test_score" in facts:` | Comprova que els dos noms existeixen. | Calcular només quan hi ha prou informació. |
| `train["value"] - test["value"]` | Resta els valors numèrics. | Obtenir la diferència. |
| `round(..., 6)` | Arrodoneix el resultat a sis decimals. | Evitar errors petits de representació en comparacions amb llindars. |
| `min(train["cf"], test["cf"])` | Tria el CF menor. | No augmentar la certesa només per fer una resta. |
| `return result` | Retorna les dades ampliades. | Passar-les al següent mòdul. |

La còpia és **superficial**: els registres interiors d'entrada es comparteixen. La
funció no els modifica; només afegeix registres nous. No promet que una modificació
posterior d'un registre compartit sigui independent de l'original.

### Per què no substituïm les dades desconegudes per zero

Si `train_score` és `0.90` però falta `test_score`, no podem calcular el gap:

| Opció | Què estaríem assumint | Risc |
|---|---|---|
| Deixar-lo absent, que és el que fem | No tenim la dada necessària. | No podrem activar les regles que la necessiten, i cal comunicar aquesta limitació. |
| Posar un gap de `0.90` | Que el test dona zero. | Crear una diferència enorme sense proves i provocar una falsa alarma. |
| Posar un gap de `0` | Que les dues puntuacions són iguals. | Ocultar una diferència real i perdre un possible problema. |

El test desconegut podria donar `0.89` o `0.50`: els gaps serien `0.01` i `0.40`.
Per això **desconegut no és zero**. Si una dada val realment zero, sí que es pot
utilitzar. I si falta el gap, altres regles amb dades conegudes poden continuar.

### Per què arrodonim

Alguns decimals no es representen exactament amb els nombres binaris de l'ordinador.
En Python, `0.90 - 0.80` pot resultar `0.09999999999999998`. Sense arrodonir, la
comparació `>= 0.10` seria falsa tot i que la resta decimal esperada és `0.10`.

El sprint fixa sis decimals. Ho hem implementat i comprovat als límits `0.10` i
`0.02`. Aquest arrodoniment és part del càlcul dels fets; no l'apliquem als percentatges
d'avaluació abans de decidir si compleixen els objectius.

### Textos taronges i comentaris verds

En el teu editor, els textos entre `"""..."""` apareixen taronges. Quan són la primera
instrucció d'un fitxer, funció o classe, són **docstrings**: documentació que Python
conserva i que es pot consultar amb `help()`. Els textos amb `#`, que hi veus verds,
són **comentaris**: Python els ignora en executar el programa.

La docstring explica què fa tota la funció. Un comentari pot explicar per què
arrodonim una resta concreta. Cap dels dos substitueix el codi que fa el càlcul.
Els colors depenen del tema de l'editor, i un text entre cometes no és necessàriament
documentació: també podria ser un missatge que el programa mostra a l'usuari.

## 8. Pas 2: com decidirem si el sistema funciona bé

El **protocol d'avaluació** defineix les regles de l'examen abans d'examinar el sistema.
Hem implementat els criteris, les funcions que els apliquen i el programa que recorre
els casos. Bernie ha revisat els pacients i ha demanat executar l'avaluació amb el
protocol fixat. Ja tenim els recomptes; les revisions de l'Alex continuen pendents.

La configuració és a [`evaluation/protocol.json`](../../evaluation/protocol.json):

```json
{
  "protocol_id": "2026-12-01-primary-v1",
  "detection_cf_min": 0.5,
  "q1_min_detection_rate": 0.8,
  "q2_max_false_alarm_rate": 0.1
}
```

**JSON** és un format de text per guardar dades estructurades. Aquí separem els valors
configurables de les instruccions Python que els utilitzen. `protocol_id` identifica
la versió del criteri, perquè dos resultats només es poden comparar bé si sabem amb
quines condicions s'han obtingut.

### Primer: decidir què compta com a detecció

`detection_cf_min = 0.5` significa que un diagnòstic amb CF almenys `0.5` compta.
Un CF `0.5` sí que entra; un `0.499999` no. Els fets intermedis no són diagnòstics.

Un avís amb CF `0.4` continua existint a la sortida del motor, però no compta com a
detecció per aquest protocol. Si era un diagnòstic esperat, comptarà com a **no detectat**.
No l'eliminarem dels casos per millorar artificialment el resultat.

El valor `0.5` separa els indicis febles de suport moderat en l'escala actual. No
vol dir «50% de probabilitat», ni hem demostrat que sigui el millor llindar possible.

### Q1: detectem els problemes esperats?

```text
Q1 = diagnòstics esperats detectats / total de diagnòstics esperats
```

Comptem diagnòstics esperats per cas, no simplement casos amb algun avís. Si un cas
té dos problemes esperats i només en detectem un, aporta un encert de dos possibles.
La proposta implementada exigeix **Q1 >= 0.80**: quatre de cada cinc deteccions esperades.
Per exemple, 16 de 20 compleix l'objectiu. Aquest és un exemple didàctic, no un resultat.

### Q2: molestem els casos sans amb falses alarmes?

```text
Q2 = casos sans amb almenys un diagnòstic comptat / total de casos sans
```

Una falsa alarma és assenyalar un problema en un cas definit com a sa. Un cas sa amb
tres diagnòstics compta com **un cas afectat**, no com tres casos. El màxim és **Q2 <= 0.10**.

Amb 10 casos sans, una falsa alarma és un 10% i compleix el límit. Amb 9, una és
aproximadament un 11,1% i no el compleix. El nombre de casos importa. No afegirem
casos fàcils després de veure els resultats per rebaixar el percentatge.

Si no hi ha casos sans, Q2 és **no calculable** (`None` en Python), no un 0% d'errors.
Tampoc podem afirmar una bona detecció Q1 si no hi ha diagnòstics esperats per provar.

### Q3: aporta alguna cosa el raonament?

Compararem els mateixos pacients amb quatre configuracions del motor:

| Configuració prevista | Encadenament | Factors de certesa |
|---|---|---|
| Completa | Activat | Activats |
| Sense CF | Activat | Desactivats |
| Sense encadenament | Desactivat | Activats |
| Llista simple | Desactivat | Desactivats |

Això és una **ablació**: treure una característica per observar què canvia. No
pressuposem que la versió completa guanyarà. Amb CF desactivats, el contracte preveu
tractar com a `1.0` la certesa de les conclusions activades; això és una condició de
l'experiment, no una certesa mesurada. Aquest experiment encara no s'ha executat.

### Què fa cada funció del protocol

| Funció | Què fa | Què no fa |
|---|---|---|
| `validate_protocol` | Comprova noms, tipus i rangs dels paràmetres. | No determina si un llindar és científicament òptim. |
| `load_protocol` | Llegeix el JSON i el valida; admet una ruta alternativa. | No executa casos ni tria automàticament els millors valors. |
| `detected_diagnoses` | Selecciona els diagnòstics que arriben al CF mínim. | No genera les conclusions: les ha de rebre del motor. |
| `assess_targets` | Rep recomptes, calcula Q1/Q2 i comprova els objectius. Conserva també la configuració i els recomptes. | No recorre pacients, no invoca el motor ni genera l'informe complet. |

El codi rebutja valors com `80` quan espera `0.80`, noms mal escrits, claus absents
o nombres no vàlids. És preferible informar d'un error que avaluar silenciosament
amb un criteri diferent del que pensàvem.

### Per què aquests valors i com els podem canviar

El `80%` és un objectiu de cobertura del prototip; el `10%` és una tolerància limitada
a falses alarmes. Són decisions d'enginyeria documentades abans d'obtenir resultats,
no percentatges extrets d'un article ni garanties de fiabilitat fora dels casos provats.

| Canvi | Efecte, mantenint les mateixes conclusions |
|---|---|
| Baixar el CF mínim a `0.3` | Comptar més avisos; pot augmentar deteccions i falses alarmes. |
| Pujar-lo a `0.8` | Comptar menys avisos; pot perdre diagnòstics moderats. |
| Pujar Q1 mínim a `0.9` | Exigir més deteccions per aprovar, sense alterar els diagnòstics. |
| Baixar Q2 màxim a `0.05` | Exigir menys casos sans amb alarmes per aprovar, sense alterar els diagnòstics. |

Podem copiar el JSON amb un altre nom, donar-li un ID nou i passar-ne la ruta a
`load_protocol`. Això ja està comprovat amb tests. El runner ara també admet l'opció
`--protocol` per seleccionar aquest fitxer des de la terminal, sense canviar el codi.

Cal conservar el resultat del protocol original. Si canviem els valors després de
veure resultats, presentarem la variant com una exploració o **anàlisi de sensibilitat**:
estudiar quant canvia el resultat quan canviem un paràmetre. No la farem passar pel
criteri original. Hem documentat com a candidats `0.3`, `0.5` i `0.8` per al CF mínim.

Canviar el CF d'una regla o el seu llindar de símptoma és una altra cosa: modifica
el coneixement i pot modificar les conclusions. No ho fa `protocol.json` i requereix
revisar la justificació de la regla amb el seu responsable.

La [decisió del protocol](../decisions/2026-12-01-evaluation-protocol.md) recull tots
els motius, les alternatives i un paràgraf preparat per a l'informe IEEE. Bernie va
delegar l'elecció i la implementació a Codex; no s'ha registrat l'aprovació de l'Alex.

## 9. Tests i avaluació: dues comprovacions diferents

### Pas 3: el programa que organitza l'examen

Hem creat [`evaluation/run_evaluation.py`](../../evaluation/run_evaluation.py).
En diem **runner** perquè és el programa que executa la seqüència d'avaluació. No és
qui diagnostica: fa arribar les dades al motor i després compara la resposta amb
allò que esperàvem.

El procés és:

1. Llegir la configuració, les regles, els tipus de fets i tots els fitxers de pacients.
2. Comprovar que no hi ha noms desconeguts, valors invàlids o identificadors repetits.
3. Convertir cada valor del pacient en un fet amb `value` i `cf = 1.0` i afegir els
   càlculs de `computed.py`. Els valors absents continuen desconeguts.
4. Cridar el motor amb les opcions del mode que estem provant.
5. Comparar els diagnòstics que superen el CF mínim amb els esperats.
6. Repetir-ho en els quatre modes i preparar les taules i els detalls.

La funció `evaluate(patients, rules, infer_fn)` avalua un mode. `infer_fn` vol dir
«la funció de diagnòstic que li passem»: a l'avaluació real serà el motor de l'Alex;
als tests és una funció simulada. `run_modes` coordina les quatre passades.

**Exemple inventat per entendre els recomptes:** esperem overfitting i avaluació amb
dades d'entrenament en un cas. El motor només detecta overfitting i també retorna un
avís de mètrica enganyosa que no esperàvem. El resultat és un diagnòstic esperat detectat,
un de perdut i un d'inesperat. Q1 rep **1 de 2**, no «un pacient encertat». L'avís
inesperat es registra a part. En un pacient sa, diversos avisos compten com **un cas
amb falsa alarma** per a Q2. L'avaluador no canvia les etiquetes esperades.

El 2 de desembre hem executat aquesta ordre des de l'arrel del repositori:

```powershell
uv run python -m evaluation.run_evaluation
```

El programa ha llegit `evaluation/patients/*.json` i ha creat dos fitxers:

| Sortida | Per a què serveix |
|---|---|
| `evaluation/results.md` | Taula llegible amb Q1, Q2, els avisos inesperats, els objectius i els detalls de cada cas. |
| `evaluation/results.json` | Còpia exacta de dades, regles, protocol i resultats, inclosos avisos que no superen el llindar. |

**Aquests fitxers encara no s'han generat al repositori.** Els informes de les proves
es creen en carpetes temporals amb casos artificials, no com a resultats del projecte.

Per a una variant, l'ordre admet `--patients`, `--protocol` i `--output`. Per exemple,
després de crear expressament un fitxer de protocol alternatiu:

```powershell
uv run python -m evaluation.run_evaluation --protocol evaluation/protocol-strict.json --output evaluation/results-strict.md
```

`protocol-strict.json` és un nom d'exemple; no hem creat aquesta variant. Si ja existeix
el Markdown de sortida o el JSON associat, el runner s'atura abans d'avaluar. Cal
escollir un altre nom: així no esborrem un resultat anterior sense voler.

El JSON guarda una **instantània** (*snapshot*): una còpia de les entrades utilitzades.
També guarda la data en UTC, el commit del codi si Git està disponible i una empremta
SHA-256 de les dades. L'empremta és un identificador per detectar canvis, no una nota
de qualitat. Si hi ha codi sense commit, això també queda indicat; abans de l'experiment
principal convé tenir una versió del codi guardada que es pugui recuperar.

El runner comprova que el motor accepti `chaining` i `use_cf`. La implementació de
l'Alex rebuda el 2 de desembre ja inclou aquestes opcions i l'execució dels quatre
modes s'ha completat. Si falten pacients, hi ha dades invàlides o el motor no està
preparat, el programa retorna un error clar i no crea un informe d'èxit.

La validació dels pacients comprova el format, però no pot decidir si l'escenari és
realista o si l'etiqueta esperada està ben pensada. Acceptar un conjunt petit per fer
proves tampoc significa que compleixi els requisits del benchmark final.

### Com hem comprovat aquest programa

Un **test unitari** comprova un comportament concret del codi amb una resposta
esperada. Per exemple: si falta la puntuació de test, no s'ha de calcular el gap.
El test pot detectar que el programa fa una resta incorrecta o ignora un llindar.

El **benchmark** comprova si el sistema diagnostica adequadament un conjunt de
casos. Un codi que executa perfectament una regla poc útil pot passar tests unitaris
i, tot i així, obtenir mals resultats al benchmark. Necessitem les dues comprovacions.

En els tests podem utilitzar una **funció simulada** que retorna una resposta
preparada, en lloc del motor real. Això permet provar com es presenta o es compta
una resposta abans que el motor estigui implementat. No valida el raonament real.

Comprovacions registrades durant el treball, totes l'1 de desembre de 2026:

| Moment | Resultat de la suite local | Què s'havia afegit |
|---|---|---|
| Després dels fets calculats | 30 tests correctes | 18 casos nous de càlcul. |
| Després del protocol | 69 tests correctes | 39 casos nous de configuració i criteris. |
| Després del merge de la interfície | 140 tests correctes i 1 mòdul omès | Tests de terminal; el mòdul web es va ometre perquè falta Streamlit. |
| Després del runner | 174 tests correctes i 1 mòdul omès | 34 casos nous per comprovar recomptes, quatre modes, fitxers, errors i protecció de resultats. |
| Després dels pacients d'overfitting | 180 tests correctes i 1 mòdul omès | 6 comprovacions noves de format, cobertura i parelles al voltant dels llindars. Encara no són resultats del benchmark. |
| Després del pull del motor i dels altres pacients | 271 tests correctes i 1 mòdul omès | Inclou els tests nous de l'Alex i 20 comprovacions de pacients en total. Cap resultat del benchmark. |
| Després d'incorporar Streamlit i registrar la revisió | 280 tests correctes, cap omissió | També passen els 9 tests de la web. En aquell moment el benchmark encara estava pendent. |
| Després del pull de la web renovada | 291 tests correctes, cap omissió | També passa una consulta addicional de 13 preguntes amb el motor real. La comprovació visual continua pendent. |

Aquests són resultats de comprovacions ja fetes, no una nova execució per escriure
aquesta guia. El creixement del recompte indica més comprovacions, no necessàriament
més precisió diagnòstica. A continuació es mostren els resultats de la primera
execució del benchmark, que és una comprovació separada.

### Primera avaluació: què ha sortit i què significa

Hem executat **els mateixos 46 pacients** amb les quatre configuracions, mantenint
el protocol fixat abans de veure resultats: CF mínim 0,5, Q1 mínim 80% i Q2 màxim 10%.
Hi ha 24 casos amb problemes esperats i 22 sans; els primers contenen **32 diagnòstics
esperats**, perquè un pacient pot tenir diversos problemes.

| Mode | Q1: diagnòstics esperats detectats | Q2: casos sans amb algun avís que compta | Compleix els dos objectius? |
|---|---:|---:|---|
| Complet | 27/32 = **84,38%** | 1/22 = **4,55%** | Sí |
| Sense CF | 32/32 = 100% | 4/22 = 18,18% | No: massa falses alarmes |
| Sense encadenament | 17/32 = 53,12% | 0/22 = 0% | No: perd massa diagnòstics |
| Checklist, sense les dues coses | 20/32 = 62,50% | 0/22 = 0% | No: perd massa diagnòstics |

**El mode complet compleix els objectius en aquests casos.** El 84,38% no és una
accuracy global ni el percentatge de pacients encertats: és la part dels 32 problemes
esperats que detecta. Tampoc demostra que funcionarà igual amb models del món real.

**Què falla al mode complet?**

- Tres problemes de preprocessament (LEAK-P03, P11 i P14) produeixen un avís amb
  CF 0,4. Existeix l'avís, però queda per sota de 0,5 i no compta com a detecció.
- Dos avisos de possible filtració oculta (LEAK-P05 i P09) tenen CF 0,3 i passa el
  mateix. P05 descriu una variable posterior al resultat; P09 és una prova del llindar.
- MET-P15 és un cas sa amb F1 de la classe minoritària ben contextualitzat, però
  rep `misleading_f1` amb CF 0,7. La regla és massa general per distingir aquest
  context, que el qüestionari no recull. És l'única falsa alarma que compta.

Per famílies de pacients, el mode complet detecta 10/10 diagnòstics d'overfitting,
10/10 de mètriques i 7/12 de leakage. Això mostra que la bona xifra global amaga una
debilitat concreta en leakage. Detectar tots els problemes esperats de mètriques
tampoc evita que hi hagi el fals avís de MET-P15.

**Què respon Q3?** L'encadenament permet unir passos: augmenta les deteccions de
17 a 27 quan mantenim els CF. Però també activa la regla massa general del cas F1.
Els CF redueixen els avisos que compten sobre casos sans de 4 a 1, a canvi que cinc
problemes esperats es quedin en avisos febles. Sense CF també apareixen dos diagnòstics
inesperats de filtració en casos que ja tenien un altre problema, OVF-P05 i OVF-P11;
es registren a part perquè no són casos sans. El checklist s'equivoca menys amb els
sans d'aquest conjunt, però detecta força menys problemes: no podem jutjar-lo només
pel seu 0% de falses alarmes.

Hem comprovat els recomptes a partir del JSON desat i hem verificat les empremtes
de les entrades. L'execució correspon al commit `9ced94b`, amb l'arbre de treball
net. **No hem canviat les etiquetes, les regles ni els llindars després de veure
resultats.** Els fitxers de resultats ja existeixen: una altra execució haurà d'usar
un nom nou amb `--output` i explicar què canvia; no sobreescriurem aquesta primera prova.

Pots llegir la [taula i els casos](../../evaluation/results.md) i
l'[anàlisi per a l'informe](../../evaluation/analysis.md). Queda revisar la interpretació
i completar les revisions de l'Alex. Els casos són sintètics, escollits coneixent el
disseny i no independents del tot: són evidència del comportament d'aquest prototip,
no una validació general. No s'ha comprovat aquí la consulta web/terminal completa.

## 10. L'entorn que hem preparat

**Python** és el llenguatge del projecte. **uv** és l'eina que utilitzem per preparar
l'entorn i executar el codi amb les dependències adequades.

| Element | Per a què serveix |
|---|---|
| `.venv` | Entorn virtual: instal·lació aïllada de les dependències del projecte. Git l'ignora. |
| `pyproject.toml` | Configuració del projecte, requisits, ordre d'entrada i opcions de pytest. |
| `uv.lock` | Registre de les versions resoltes per poder repetir la instal·lació. |
| `pytest` | Eina que executa els tests i informa de quins passen o fallen. |
| `PATH` | Llista de carpetes on la terminal busca ordres com `uv`. |

Vam trobar `uv` instal·lat, vam afegir-ne la carpeta al PATH d'usuari i vam crear
`.venv`. uv va seleccionar Python natiu de Windows 3.12.10, tot i que una altra
instal·lació de Python també era accessible a la terminal.

Des de la carpeta del repositori:

```powershell
uv sync --locked
uv run doctor-ml
uv run pytest
```

La primera ordre sincronitza l'entorn i exigeix que el lockfile sigui vigent; la
segona inicia la terminal de Doctor ML; la tercera executa els tests. El motor ja
està implementat; queda comprovar una consulta completa amb les peces integrades.

No cal tornar a instal·lar-ho tot cada vegada. Si una terminal antiga no troba `uv`,
pot necessitar que la tornis a obrir perquè incorpori el PATH actualitzat.
La web d'en Joel requereix Streamlit, ara inclòs com a dependència fixa del projecte;
`uv sync --locked` també el prepara.

## 11. Git: què hem fet amb els canvis

| Terme | Significat pràctic |
|---|---|
| Repositori local | Els fitxers i l'historial Git del teu ordinador. |
| Remot (`origin`) | El repositori compartit a GitHub. |
| Branca | Una línia de treball de l'historial. Actualment treballem a `main`, segons el sprint. |
| `git add` | Selecciona quins canvis entraran en el pròxim commit. |
| Commit | Desa una versió dels canvis seleccionats a l'historial local. No els puja a GitHub. |
| Pull | Obté canvis del remot i intenta integrar-los a la branca actual. |
| Merge | Uneix dues línies d'historial, preservant els commits de totes dues. |
| Push | Envia commits locals al remot perquè els altres els puguin obtenir. |

El primer problema era que estàvem en una branca antiga. Després vam treballar amb
la versió actual de `main`. Vam guardar commits per a la preparació, els fets
calculats i el protocol. Més tard, el teu pull va trobar feina nova d'en Joel i va
deixar un merge pendent d'acabar. No faltaven els nostres commits: ja existien.
Vam comprovar la combinació i completar el commit d'unió.

Historial local dels blocs que hem guardat fins a aquesta guia:

| Commit | Contingut |
|---|---|
| `e9bc412` | Documentació de preparació i entorn. |
| `c78794e` | Fets calculats, tests i journal. |
| `f48bf17` | Protocol configurable i justificació. |
| `e270996` | Merge amb la terminal i web rebudes del remot. |
| `d9e9773` | Guia viva del projecte en català. |
| `145f0bf` | Confirmació de la revisió dels passos 1 i 2; publicat al remot amb la feina anterior. |
| `70bae47` | Programa d'avaluació, quatre modes, informes reproduïbles i tests simulats. |
| `486c177` | Confirmació de la revisió del pas 3; publicat al remot juntament amb el runner. |
| `908b554` | Pacients d'overfitting, comprovacions i documentació del pas 4; Bernie confirma que els ha revisat i n'ha fet el push. |

Bernie ha autoritzat fer commits en acabar blocs coherents. L'1 de desembre ha
confirmat que ha revisat els passos 1 i 2 i ha autoritzat explícitament el push de
la feina acumulada. Aquesta autorització correspon a aquesta publicació; no implica
una autorització general per pujar futurs canvis. Guardar un commit, per si sol,
no significa que la revisió humana s'hagi completat.

Després, Bernie també ha confirmat la revisió del pas 3 i n'ha autoritzat el push,
que ja s'ha completat. Bernie també ha confirmat que ha revisat el pas 4 i n'ha fet
el push. Hem comprovat directament que el remot conté `908b554`. L'actualització
posterior que registra aquesta revisió es va guardar al commit `a248ee7`, també
present al remot abans del pull del 2 de desembre. Aquest pull ha incorporat el motor
de l'Alex fins a `a9e407d`. Després hem integrat `bb58cfd`, que incorpora Streamlit.
Bernie ha revisat els nous pacients de leakage i mètriques i ha autoritzat el commit
i push d'aquest bloc. Les revisions restants les farà l'Alex.

## 12. Què queda i amb quin objectiu

Seguim la secció de Bernie de [sprint-tasks.md](../sprint-tasks.md):

| Pas | Estat actual | Objectiu del treball que falta |
|---|---|---|
| 0. Entorn Windows | Fet | Mantenir les comprovacions quan integrem canvis. |
| 1. Fets calculats | Implementat i amb tests; Bernie confirma la revisió | Mantenir les comprovacions i ampliar l'explicació si apareixen dubtes nous. |
| 2. Protocol | Implementat i documentat; Bernie confirma la revisió | Aplicar-lo a l'avaluador; no atribuir a l'Alex una aprovació no registrada. |
| 3. Programa d'avaluació | Implementat, revisat i executat amb el motor real | Revisar la interpretació dels resultats i incorporar-la a l'informe. |
| 4. Pacients d'overfitting | 15 casos comprovats, revisats per Bernie i publicats | Conservar-los per a l'avaluació i analitzar els resultats. |
| Suport a l'Alex i en Joel | 31 pacients nous revisats per Bernie i inclosos en l'avaluació | Completar les revisions pendents amb l'Alex. |
| 5. Journal | En curs | Conservar el registre de decisions, comprovacions i ús d'IA. |

Un **pacient** és un cas amb dades d'entrada i diagnòstics esperats. Un pacient sa
té una llista de diagnòstics esperats buida. Inicialment seran casos escrits a mà;
no afirmarem que són resultats mesurats en models entrenats si no ho són.

El sprint demana almenys 10 casos per família, amb almenys 3 sans i dos casos al
voltant d'un llindar. El repartiment inicial assignava a Bernie els d'overfitting,
a en Joel els de mètriques i a l'Alex els de leakage. El 2 de desembre Bernie ha
demanat completar també els altres dos fitxers amb Codex. Això resol la feina pendent,
però redueix la independència del disseny dels casos i ho hem de declarar a l'informe.

Hem provat el programa d'avaluació amb un motor simulat i ara el motor real ja hi és.
L'avaluació dels quatre modes ja s'ha fet a petició de Bernie, sense donar per
acabades les revisions de l'Alex. També hem informat de diagnòstics inesperats en casos amb problemes,
perquè detectar-ne un correctament no amagui altres avisos incorrectes.

### Pas 4: els pacients que hem preparat

El fitxer [overfitting.json](../../evaluation/patients/overfitting.json) conté
**15 situacions inventades però plausibles**, redactades amb Codex sota la teva
responsabilitat. No hem entrenat aquests models: les puntuacions formen part de
l'enunciat de cada cas. Hi ha **8 casos amb problemes esperats i 7 controls sense
diagnòstics esperats**. Entre els 8 primers hi ha 10 diagnòstics esperats en total,
perquè un cas en té tres. Aquest total és el denominador de Q1 per a aquest fitxer.

Pensa en cada pacient com un exercici amb un solucionari escrit abans de corregir-lo:

| Camp | Què has d'entendre |
|---|---|
| `description` | Explica la situació del model i com s'ha avaluat. |
| `facts` | Les 13 respostes que rebrà Doctor ML. Els càlculs i els CF els afegirà el runner. |
| `expected_diagnoses` | El solucionari: els problemes que esperem detectar. `[]` vol dir cap. |
| `label_rationale` | Justifica per què hem escollit aquestes respostes esperades. |
| `review_status` | Ara és `reviewed`: registra la teva confirmació de revisió. No significa que el motor s'hagi provat ni que encerti. |

Els cinc primers casos exemplifiquen cinc problemes: rendir molt millor entrenant
que amb dades noves; presentar la nota d'entrenament com a avaluació; publicar la
millor nota d'una cerca de configuracions; consultar repetidament el test per decidir;
i confiar massa en una nota molt alta amb poques mostres. El cas P14 en combina tres.

Els controls serveixen per comprovar que el sistema també sap quedar-se callat.
Inclouen una avaluació correcta amb dades reservades, validació creuada ben preparada
i un model amb una nota alta legítima (P15). **Una bona nota, tota sola, no demostra
que hi hagi filtració de dades.** Per això P15 conserva `[]` en tots quatre modes,
encara que algun mode acabi produint un fals avís.

També hem preparat parelles on només canvia una dada:

| Parella | Canvi | Per què la comprovem |
|---|---|---|
| P09 / P10 | Gap de 0,10 / 0,09 | Veure què passa just al límit del senyal de sobreajustament. |
| P11 / P12 | 299 / 300 mostres | Comprovar el tall escollit per al conjunt petit. |
| P11 / P13 | Puntuació de 0,95 / 0,949 | Comprovar el tall de puntuació molt alta. |

**Una mostra addicional no transforma científicament un model en fiable.** Aquestes
parelles comproven les definicions operatives del projecte, no demostren que els
llindars siguin òptims. Un gap de 0,09 tampoc prova que no existeixi sobreajustament.
La [decisió dels pacients](../decisions/2026-12-01-overfitting-patients.md) explica
aquestes limitacions i les alternatives per a l'informe.

`tests/test_patients.py` comprova format, cobertura dels cinc diagnòstics, controls
amb informació completa i que cada parella canviï només la dada prevista. **No crida
el motor ni comprova si encerta:** aquesta és la feina del benchmark, que ja hem executat.

Has confirmat que ja has revisat aquest pas. Per repassar-lo, llegeix `description`, compara-la amb `facts` i intenta
justificar `expected_diagnoses` abans de mirar `label_rationale`. Comença per P01,
P06, P09/P10 i P14, i després revisa la resta. Podem corregir els casos amb motius
documentats abans d'avaluar-los; després de veure els resultats no canviarem el
solucionari per fer que el sistema sembli millor.

### Ampliació del 2 de desembre: els pacients que faltaven

A petició teva, hem redactat també els fitxers que tenien assignats l'Alex i en Joel:

| Fitxer | Casos amb problemes esperats | Controls amb llista buida | Total |
|---|---:|---:|---:|
| [data_leakage.json](../../evaluation/patients/data_leakage.json) | 8 | 7 | 15 |
| [misleading_metrics.json](../../evaluation/patients/misleading_metrics.json) | 8 | 8 | 16 |
| Overfitting, ja revisat | 8 | 7 | 15 |
| **Total** | **24** | **22** | **46** |

Els de **leakage** cobreixen selecció de variables abans de separar les dades,
individus compartits entre entrenament i test, preprocessament i sobremostreig
abans de separar, i sospites de filtració oculta. Els de **mètriques** cobreixen
accuracy, F1 i ROC-AUC mal interpretats, poc avantatge respecte del baseline i
comparacions entre conjunts amb proporcions de classes diferents.

Tots inclouen les 13 dades d'entrada, una explicació i el motiu del diagnòstic esperat.
Són casos sintètics. Els nous camps indiquen `designed_by: Bernie` com a responsable
de l'encàrrec, `generation_tool: Codex` i `planned_owner: Alex` o `Joel` per conservar
el repartiment inicial. No atribuïm la redacció ni l'aprovació als companys.
Els 31 casos nous tenen `review_status: reviewed`, després de la teva confirmació;
els teus 15 anteriors no canvien. Això no atribueix a l'Alex una revisió ja acabada.

Hi ha tres idees que convé revisar especialment:

- **Problema present però avís feble:** un preprocessament fet amb totes les dades
  continua sent un problema esperat, encara que el seu CF de 0,4 no arribi al tall
  de 0,5. A Q1 comptaria com a no detectat; no esborrem l'etiqueta per millorar la nota.
- **Informació que no podem expressar:** LEAK-P05 descriu una variable coneguda només
  després del resultat. El qüestionari no té una pregunta específica per a això.
  El motor només llegeix `facts`, no la narració: aquest cas explora aquesta limitació.
- **Un avís massa general:** MET-P15 descriu un F1 de la classe minoritària ben
  contextualitzat amb altres mètriques. L'esperem sa, però la regla general podria
  avisar perquè aquestes explicacions no caben als fets. Això seria un fals positiu.

També hi ha parelles al voltant de 0,95 de puntuació, 0,80 de classe majoritària i
0,02 de millora sobre el baseline. Com abans, comproven decisions del projecte,
no demostren que aquests números siguin òptims. La
[decisió de l'ampliació](../decisions/2026-12-02-complete-patient-families.md) recull
els motius, les alternatives i la pèrdua d'independència respecte del repartiment inicial.

**Ara queda:** revisar la interpretació de la primera avaluació, completar la inspecció
visual de la web i les descàrregues, preparar l'informe IEEE i la presentació i assajar
la demostració. Bernie confirma que l'Alex ja ha completat les revisions pendents.
No hem trobat l'informe final ni la presentació final dins del repositori; podrien
existir esborranys fora del repo. Els quatre modes ja estan
executats i analitzats; una correcció posterior requerirà un experiment nou documentat.

## 13. On trobar les explicacions i el registre original

| Document | Quan obrir-lo |
|---|---|
| Aquesta guia | Per entendre què fem, per què i com encaixa tot. |
| [Journal del sprint](../journal/2026-12-01-bernie-final-sprint.md) | Per veure els canvis, errors trobats, proves executades i ús d'IA. |
| [Journal d'introducció](../journal/2026-12-01-bernie-project-onboarding.md) | Per consultar la revisió inicial, quan el projecte encara era un esquelet. |
| [Journal de l'entorn](../journal/2026-12-01-bernie-environment-setup.md) | Per veure com es va preparar Windows. |
| [Journal del pull](../journal/2026-12-01-bernie-repository-pull.md) | Per veure quan van arribar les regles i el carregador. |
| [Decisió del protocol](../decisions/2026-12-01-evaluation-protocol.md) | Per justificar llindars i alternatives a l'informe. |
| [Decisió del runner](../decisions/2026-12-01-evaluation-runner.md) | Per entendre els tests simulats, les instantànies i la conservació dels resultats. |
| [Decisió dels pacients](../decisions/2026-12-01-overfitting-patients.md) | Per justificar els 15 escenaris, les etiquetes esperades i les limitacions de les proves. |
| [Ampliació dels pacients](../decisions/2026-12-02-complete-patient-families.md) | Per entendre els casos de leakage i mètriques i com documentem l'encàrrec de Bernie. |
| [Contractes](../contracts.md) | Per consultar els formats acordats i el funcionament previst del motor. |
| [Disseny de la base de coneixement](../knowledge-base-design.md) | Per entendre les regles, les fonts i els llindars de cada símptoma. |
| [Pla de l'informe](../report-plan.md) | Per saber com aquest treball alimentarà l'informe final. |

Els journals antics descriuen el seu moment: per exemple, l'anotació inicial que els
JSON estaven buits era certa aleshores, però ja no descriu l'estat actual. Mantindrem
aquesta guia al dia i preservarem aquell historial com a evidència del procés.

### Petita comprovació de comprensió, sense donar-la per superada

Quan revisis el codi, et pot ajudar intentar explicar amb les teves paraules:

1. Per què una accuracy del 95% no sempre és una bona notícia?
2. Quina diferència hi ha entre un valor de `0.80` i un CF de `0.80`?
3. Per què no podem inventar el gap si falta una puntuació?
4. Quina diferència hi ha entre fer passar els tests i obtenir un bon Q1?
5. Què canvia en passar el CF mínim de `0.5` a `0.8`? I en passar l'objectiu Q1 de `0.8` a `0.9`?
6. Què guarda un commit i què fa un push?

Són preguntes per orientar la lectura, no decisions que calgui prendre ni proves que
ja hagis superat. Els dubtes que surtin serviran per millorar aquest mateix document.
