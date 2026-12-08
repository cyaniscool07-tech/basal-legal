from commun import article_seo

FR = '/calories-pour-perdre-1-kg.html'
DATE = '2026-11-30'
C = 'calories-1kg'

SOURCES = [
 'Wishnofsky M. Caloric equivalents of gained or lost weight. <i>American Journal of Clinical Nutrition</i>, 1958; 6(5): 542-546.',
 'Hall KD et al. Quantification of the effect of energy imbalance on bodyweight. <i>The Lancet</i>, 2011; 378: 826-837.',
 'Thomas DM et al. Can a weight loss of one pound a week be achieved with a 3500-kcal deficit? Commentary on a commonly accepted rule. <i>International Journal of Obesity</i>, 2013; 37: 1611-1613.',
]


def tableau(cap, cols, lignes, note):
    th = ''.join(f'<th scope="col">{c}</th>' for c in cols)
    tr = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in l) + '</tr>' for l in lignes)
    return f'<div class="tableau"><table><caption>{cap}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table><p class="source">{note}</p></div>'


def calcul(aria, titre, lignes):
    return f'<div class="calcul" role="group" aria-label="{aria}"><div class="titre">{titre}</div>' + ''.join(f'<div class="ligne"><span>{a}</span><b>{b}</b></div>' for a, b in lignes) + '</div>'


EN = dict(publie=DATE,
 title='Calories to lose 1 kg: the 7,700 kcal rule',
 desc='How many calories to lose 1 kg? About 7,700 kcal of deficit: per day, per week, per month, in walking and running, and why the rule overestimates.',
 court='Calories to lose 1 kg', surtitre='Weight loss',
 h1='How many calories to lose 1 kg? The 7,700 kcal rule and its limits',
 chapeau='You read everywhere that a 7,700 kcal deficit makes you lose a kilo. It is a good ballpark for a kilo of fat, but the rule overestimates loss over several months. Here is where the figure comes from, what it means in practice, and how much walking or running it represents.',
 situation='You want to know how much to cut your calories to lose a kilo a week, or a month. <strong>With Basal:</strong> you choose your pace, the app works out the day’s calorie target, then checks against your weigh-ins that the loss follows.',
 bref='A kilo of body fat is about 7,700 kcal. To lose 1 kg a week you therefore need a deficit of about 1,100 kcal a day; for 1 kg a month, about 250 kcal a day. Over several months, real loss is slower than this calculation, because expenditure falls with weight.',
 sections=[
  ('rule', 'Where the 7,700 kcal figure comes from', '<p>Body fat is not pure fat: it also contains water and protein. A kilo of adipose tissue holds about 87% lipids, and a gram of lipid provides about 9 kcal. That gives about 7,700 kcal per kilo, the metric equivalent of the “3,500 kcal per pound” of English-language textbooks [1].</p><p class="formule"><code>deficit per day = kilos to lose × 7,700 ÷ number of days</code></p>'),
  ('week', 'How many fewer calories per week or per month', tableau('Daily deficit and theoretical loss', ['Deficit per day', 'Per week', 'Per month (30 days)'],
     [['250 kcal', '0.23 kg', '1.0 kg'], ['500 kcal', '0.45 kg', '1.9 kg'], ['750 kcal', '0.68 kg', '2.9 kg'], ['1,100 kcal', '1.0 kg', '4.3 kg']],
     'Calculated with 7,700 kcal per kilo. These figures hold mainly for the first weeks.') + '<p>A deficit of 1,100 kcal a day is a lot for most people: with an expenditure of 2,200 kcal, it means eating half of what you need. A more sustainable benchmark is to aim for 0.5 to 1% of your body weight per week; the <a href="@duree">weight loss time calculator</a> turns that into weeks.</p>'),
  ('limits', 'Why the rule overestimates loss over several months', '<p>The rule assumes your expenditure does not change. But as you lose weight you burn less: a lighter body costs less to run and to move, and the body adapts a little to the deficit. The same intake therefore gives a smaller and smaller deficit.</p><p>NIH researchers built a model that accounts for these adaptations. For an adult with overweight, each lasting cut of 10 kcal a day eventually leads to a loss of about 0.45 kg, but it takes about a year to get halfway and three years to get almost all of it [2]. A 2013 analysis confirmed that the 3,500 kcal per pound rule predicted much larger losses than those seen in trials [3].</p><p>Conversely, the first days often show <em>more</em> than the rule: the body loses water along with its glycogen stores. That is not fat.</p>'),
  ('walking', 'How much walking or running to lose 1 kg?', '<p>Using the net cost of walking that Basal uses (about 0.5 kcal per kilo of body weight per kilometre, above rest), a 70 kg person burns about 35 kcal per kilometre. For 7,700 kcal:</p>' + calcul('Examples', '70 kg person, without changing their diet',
     [('Walking: 7,700 ÷ 35 kcal per km', '≈ 220 km, or 44 h at 5 km/h'), ('Running, common benchmark of about 1 kcal per kilo per km', '≈ 110 km'), ('One hour of walking a day', '≈ 1 kg in 6 weeks')]) + '<p>Moving remains excellent for health and helps keep muscle, but losing weight through exercise alone takes a lot of kilometres. Diet is still the main lever, and the two together work best.</p>'),
  ('basal', 'The calculation in Basal', '<p>Basal starts from your estimated expenditure, subtracts the deficit for the pace you chose, then compares your intake each week with how your smoothed weight changes, using the same 7,700 kcal per kilo. If loss is slower than expected, your estimated expenditure goes down and your target follows: the rule is corrected by your data rather than applied blindly. Tracking is free, ad-free and needs no account.</p>'),
 ],
 appel=('The right deficit, checked by your scale', 'Basal works out your calories for the pace you choose, then adjusts them with your weigh-ins.'),
 sources=SOURCES,
 plus=[('duree', 'Calculator', 'How long to lose weight', 'Your timeline in weeks, depending on your pace.'),
       ('deficit', None, 'Calorie deficit', 'How much to cut, and the signs of going too far.'),
       ('combien', None, 'How many calories per day', 'Ballpark figures by profile.')])

ES = dict(publie=DATE,
 title='Calorías para perder 1 kg: la regla de las 7700 kcal',
 desc='¿Cuántas calorías para perder 1 kg? Unas 7700 kcal de déficit: por día, semana y mes, en caminar y correr, y por qué la regla sobrestima.',
 court='Calorías para perder 1 kg', surtitre='Pérdida de peso',
 h1='¿Cuántas calorías para perder 1 kg? La regla de las 7700 kcal y sus límites',
 chapeau='Se lee en todas partes que hace falta un déficit de 7700 kcal para perder un kilo. Es una buena referencia para un kilo de grasa, pero la regla sobrestima la pérdida a lo largo de varios meses. Te explicamos de dónde viene la cifra, qué supone en la práctica y cuánto caminar o correr representa.',
 situation='Quieres saber cuánto reducir tus calorías para perder un kilo por semana, o por mes. <strong>Con Basal:</strong> eliges tu ritmo, la aplicación calcula el objetivo de calorías del día y luego comprueba con tus pesajes que la pérdida sigue el plan.',
 bref='Un kilo de grasa corporal equivale a unas 7700 kcal. Para perder 1 kg por semana hace falta, por tanto, un déficit de unas 1100 kcal al día; para 1 kg al mes, unas 250 kcal al día. A lo largo de varios meses, la pérdida real es más lenta que este cálculo, porque el gasto baja con el peso.',
 sections=[
  ('rule', 'De dónde viene la cifra de 7700 kcal', '<p>La grasa corporal no es grasa pura: también contiene agua y proteínas. Un kilo de tejido adiposo contiene alrededor de un 87 % de lípidos, y un gramo de lípidos aporta unas 9 kcal. Se llega así a unas 7700 kcal por kilo, el equivalente métrico de las «3500 kcal por libra» de los manuales en inglés [1].</p><p class="formule"><code>déficit diario = kilos a perder × 7700 ÷ número de días</code></p>'),
  ('week', 'Cuántas calorías menos por semana o por mes', tableau('Déficit diario y pérdida teórica', ['Déficit al día', 'Por semana', 'Por mes (30 días)'],
     [['250 kcal', '0,23 kg', '1,0 kg'], ['500 kcal', '0,45 kg', '1,9 kg'], ['750 kcal', '0,68 kg', '2,9 kg'], ['1100 kcal', '1,0 kg', '4,3 kg']],
     'Cálculo con 7700 kcal por kilo. Estas cifras valen sobre todo para las primeras semanas.') + '<p>Un déficit de 1100 kcal al día es mucho para la mayoría de la gente: con un gasto de 2200 kcal, equivale a comer la mitad de lo que necesitas. Una referencia más sostenible es apuntar al 0,5 a 1 % de tu peso por semana; la <a href="@duree">calculadora de tiempo</a> lo traduce en semanas.</p>'),
  ('limits', 'Por qué la regla sobrestima la pérdida a varios meses', '<p>La regla supone que tu gasto no cambia. Pero al perder peso gastas menos: un cuerpo más ligero cuesta menos de mantener y de mover, y el cuerpo se adapta un poco al déficit. La misma ingesta da por tanto un déficit cada vez menor.</p><p>Investigadores de los NIH construyeron un modelo que tiene en cuenta estas adaptaciones. Para un adulto con sobrepeso, cada reducción duradera de 10 kcal al día acaba haciendo perder unos 0,45 kg, pero hace falta alrededor de un año para alcanzar la mitad y tres años para casi todo [2]. Un análisis de 2013 confirmó que la regla de las 3500 kcal por libra predecía pérdidas claramente mayores que las observadas en los ensayos [3].</p><p>Al revés, los primeros días suelen mostrar <em>más</em> de lo que dice la regla: el cuerpo pierde agua junto con sus reservas de glucógeno. No es grasa.</p>'),
  ('walking', '¿Cuánto caminar o correr para perder 1 kg?', '<p>Con el coste neto de caminar que usa Basal (unas 0,5 kcal por kilo de peso y por kilómetro, por encima del reposo), una persona de 70 kg gasta unas 35 kcal por kilómetro. Para 7700 kcal:</p>' + calcul('Ejemplos', 'Persona de 70 kg, sin cambiar su alimentación',
     [('Caminar: 7700 ÷ 35 kcal por km', '≈ 220 km, es decir, 44 h a 5 km/h'), ('Correr, referencia habitual de 1 kcal por kilo y por km', '≈ 110 km'), ('Una hora de caminata al día', '≈ 1 kg en 6 semanas')]) + '<p>Moverse sigue siendo excelente para la salud y ayuda a conservar el músculo, pero perder peso solo con deporte exige muchos kilómetros. La alimentación sigue siendo la palanca principal, y las dos juntas funcionan mejor.</p>'),
  ('basal', 'El cálculo en Basal', '<p>Basal parte de tu gasto estimado, resta el déficit correspondiente al ritmo elegido y luego compara cada semana tu ingesta con la evolución de tu peso suavizado, con las mismas 7700 kcal por kilo. Si la pérdida es más lenta de lo previsto, tu gasto estimado baja y tu objetivo lo sigue: la regla se corrige con tus datos en lugar de aplicarse a ciegas. El seguimiento es gratuito, sin publicidad y sin cuenta.</p>'),
 ],
 appel=('El déficit adecuado, comprobado por tu báscula', 'Basal calcula tus calorías para el ritmo elegido y luego las ajusta con tus pesajes.'),
 sources=SOURCES,
 plus=[('duree', 'Calculadora', 'Cuánto tiempo para perder peso', 'Tu plazo en semanas según tu ritmo.'),
       ('deficit', None, 'El déficit calórico', 'Cuánto recortar, y las señales de exceso.'),
       ('combien', None, 'Cuántas calorías al día', 'Cifras de referencia según el perfil.')])

DE = dict(publie=DATE,
 title='Kalorien für 1 kg abnehmen: die 7.700-kcal-Regel',
 desc='Wie viele Kalorien für 1 kg abnehmen? Rund 7.700 kcal Defizit: pro Tag, Woche und Monat, in Gehen und Laufen, und warum die Regel überschätzt.',
 court='Kalorien für 1 kg abnehmen', surtitre='Abnehmen',
 h1='Wie viele Kalorien für 1 kg abnehmen? Die 7.700-kcal-Regel und ihre Grenzen',
 chapeau='Überall liest man, dass ein Defizit von 7.700 kcal ein Kilo abnehmen lässt. Für ein Kilo Fett ist das eine gute Größenordnung, aber über mehrere Monate überschätzt die Regel den Verlust. Hier erfährst du, woher die Zahl kommt, was sie praktisch bedeutet und wie viel Gehen oder Laufen sie entspricht.',
 situation='Du willst wissen, wie viele Kalorien du einsparen musst, um ein Kilo pro Woche oder pro Monat abzunehmen. <strong>Mit Basal:</strong> Du wählst dein Tempo, die App berechnet das Kalorienziel des Tages und prüft dann anhand deiner Wiegungen, ob der Verlust mitzieht.',
 bref='Ein Kilo Körperfett entspricht etwa 7.700 kcal. Für 1 kg pro Woche brauchst du also ein Defizit von etwa 1.100 kcal pro Tag, für 1 kg pro Monat etwa 250 kcal pro Tag. Über mehrere Monate ist der echte Verlust langsamer als diese Rechnung, weil der Verbrauch mit dem Gewicht sinkt.',
 sections=[
  ('rule', 'Woher die Zahl von 7.700 kcal kommt', '<p>Körperfett ist kein reines Fett: Es enthält auch Wasser und Protein. Ein Kilo Fettgewebe besteht zu etwa 87 % aus Lipiden, und ein Gramm Lipid liefert etwa 9 kcal. Das ergibt rund 7.700 kcal pro Kilo, das metrische Gegenstück zu den „3.500 kcal pro Pfund“ englischsprachiger Lehrbücher [1].</p><p class="formule"><code>Defizit pro Tag = abzunehmende Kilo × 7.700 ÷ Anzahl der Tage</code></p>'),
  ('week', 'Wie viele Kalorien weniger pro Woche oder Monat', tableau('Tägliches Defizit und theoretischer Verlust', ['Defizit pro Tag', 'Pro Woche', 'Pro Monat (30 Tage)'],
     [['250 kcal', '0,23 kg', '1,0 kg'], ['500 kcal', '0,45 kg', '1,9 kg'], ['750 kcal', '0,68 kg', '2,9 kg'], ['1.100 kcal', '1,0 kg', '4,3 kg']],
     'Berechnet mit 7.700 kcal pro Kilo. Diese Zahlen gelten vor allem für die ersten Wochen.') + '<p>Ein Defizit von 1.100 kcal pro Tag ist für die meisten Menschen viel: Bei einem Verbrauch von 2.200 kcal heißt das, nur die Hälfte des Bedarfs zu essen. Ein besser durchzuhaltender Richtwert sind 0,5 bis 1 % des Körpergewichts pro Woche; der <a href="@duree">Abnehm-Dauer-Rechner</a> rechnet das in Wochen um.</p>'),
  ('limits', 'Warum die Regel den Verlust über Monate überschätzt', '<p>Die Regel geht davon aus, dass dein Verbrauch gleich bleibt. Doch wenn du abnimmst, verbrauchst du weniger: Ein leichterer Körper braucht weniger Energie im Betrieb und in Bewegung, und der Körper passt sich etwas an das Defizit an. Dieselbe Zufuhr ergibt also ein immer kleineres Defizit.</p><p>Forschende der NIH haben ein Modell entwickelt, das diese Anpassungen berücksichtigt. Bei einem Erwachsenen mit Übergewicht führt jede dauerhafte Senkung um 10 kcal pro Tag schließlich zu etwa 0,45 kg Verlust, aber es dauert etwa ein Jahr bis zur Hälfte und drei Jahre bis fast zum Ganzen [2]. Eine Analyse von 2013 bestätigte, dass die Regel von 3.500 kcal pro Pfund deutlich größere Verluste vorhersagte als in Studien beobachtet [3].</p><p>Umgekehrt zeigen die ersten Tage oft <em>mehr</em> als die Regel: Der Körper verliert mit seinen Glykogenspeichern Wasser. Das ist kein Fett.</p>'),
  ('walking', 'Wie viel Gehen oder Laufen für 1 kg?', '<p>Mit den Nettokosten des Gehens, die Basal verwendet (etwa 0,5 kcal pro Kilo Körpergewicht und Kilometer, über dem Ruheumsatz), verbraucht eine Person mit 70 kg etwa 35 kcal pro Kilometer. Für 7.700 kcal:</p>' + calcul('Beispiele', 'Person mit 70 kg, ohne die Ernährung zu ändern',
     [('Gehen: 7.700 ÷ 35 kcal pro km', '≈ 220 km, also 44 h bei 5 km/h'), ('Laufen, üblicher Richtwert von etwa 1 kcal pro Kilo und km', '≈ 110 km'), ('Eine Stunde Gehen pro Tag', '≈ 1 kg in 6 Wochen')]) + '<p>Bewegung bleibt hervorragend für die Gesundheit und hilft, Muskeln zu erhalten, aber nur durch Sport abzunehmen erfordert viele Kilometer. Der wichtigste Hebel bleibt die Ernährung, und beides zusammen wirkt am besten.</p>'),
  ('basal', 'Die Rechnung in Basal', '<p>Basal geht von deinem geschätzten Verbrauch aus, zieht das Defizit für das gewählte Tempo ab und vergleicht dann jede Woche deine Zufuhr mit der Entwicklung deines geglätteten Gewichts, mit denselben 7.700 kcal pro Kilo. Ist der Verlust langsamer als erwartet, sinkt dein geschätzter Verbrauch und dein Ziel folgt: Die Regel wird durch deine Daten korrigiert, statt blind angewendet. Das Tracking ist kostenlos, werbefrei und ohne Konto.</p>'),
 ],
 appel=('Das richtige Defizit, geprüft von deiner Waage', 'Basal berechnet deine Kalorien für das gewählte Tempo und passt sie dann mit deinen Wiegungen an.'),
 sources=SOURCES,
 plus=[('duree', 'Rechner', 'Wie lange dauert Abnehmen', 'Deine Dauer in Wochen je nach Tempo.'),
       ('deficit', None, 'Kaloriendefizit', 'Wie viel du einsparst und woran du ein Zuviel erkennst.'),
       ('combien', None, 'Wie viele Kalorien am Tag', 'Richtwerte je nach Profil.')])

PAGES = {l: article_seo(l, C, a, f'{l}-{C}') for l, a in (('en', EN), ('es', ES), ('de', DE))}
