from calcul_macros import ld
from commun import U, L

FR = '/combien-de-temps-pour-perdre-du-poids.html'
DATE = '2026-11-30'
C = 'duree'


def lien(cle, l):
    return U[cle][l]


def main(l, t):
    r = t['rythmes']
    ex = ''.join(f'<div class="ligne"><span>{a}</span><b>{b}</b></div>' for a, b in t['exemples'])
    mois = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in ligne) + '</tr>' for ligne in t['mois_lignes'])
    th = ''.join(f'<th scope="col">{c}</th>' for c in t['mois_cols'])
    choix = ''.join(f'<li>{x}</li>' for x in t['choix'])
    fin = ' style="margin:0"'
    inconnu = ''.join(f'<p{fin if i == 2 else ""}><strong>{a}</strong> {b}</p>' for i, (a, b) in enumerate(t['inconnu']))
    sources = ''.join(f'<li>{x}</li>' for x in t['sources'])
    return f'''<main id="contenu" class="wrap">
  <nav class="fil" aria-label="{L[l]["fil"]}"><a href="{U["accueil"][l]}">{L[l]["accueil"]}</a><span aria-hidden="true">›</span><a href="{U["calculateurs"][l]}">{t["hub"]}</a><span aria-hidden="true">›</span>{t["court"]}</nav>
  <header class="article-tete" style="border:0;padding-bottom:0">
    <p class="surtitre">{t["surtitre"]}</p>
    <h1>{t["h1"]}</h1>
    <p class="chapeau">{t["chapeau"]}</p>
  </header>

  <div class="outil">
    <form class="carte" id="calc" novalidate>
      <div class="champs">
        <div class="champ"><label for="poids">{t["poids"]}</label><input id="poids" type="number" inputmode="decimal" step="0.1" min="35" max="300" placeholder="80"></div>
        <div class="champ"><label for="perte">{t["perte"]}</label><input id="perte" type="number" inputmode="decimal" step="0.5" min="1" max="150" placeholder="10"></div>
        <div class="champ"><label for="rythme">{t["rythme"]}</label><select id="rythme"><option value="0.005">{r[0]}</option><option value="0.0075" selected>{r[1]}</option><option value="0.01">{r[2]}</option></select></div>
      </div>
    </form>
    <div class="carte resultat" aria-live="polite" aria-labelledby="res-t">
      <p class="surtitre" id="res-t">{t["duree"]}</p>
      <div class="grand"><span id="total" data-flottant="{t["flottant"]}">—</span><small>{t["semaines"]}</small></div>
      <p id="message" style="margin:14px 0 0">{t["vide"]}</p>
      <div id="sortie" hidden>
        <div class="sous">
          <div><b id="s-mois">—</b><span>{t["soit"]}</span></div>
          <div><b id="s-debut">—</b><span>{t["debut"]}</span></div>
        </div>
      </div>
    </div>
  </div>

  <div class="article" style="grid-template-columns:minmax(0,1fr);padding-top:56px">
    <div class="corps">
      <h2>{t["h_calcul"]}</h2>
      <p>{t["p_calcul"]}</p>
      <p class="formule"><code>{t["formule"]}</code></p>
      <div class="calcul" role="group" aria-label="{t["ex_aria"]}">
        <div class="titre">{t["ex_titre"]}</div>
        {ex}
      </div>

      <h2>{t["h_10"]}</h2>
      <p>{t["p_10"]}</p>

      <h2>{t["h_5"]}</h2>
      {t["p_5"]}

      <h2>{t["h_mois"]}</h2>
      <div class="tableau">
        <table>
          <caption>{t["mois_cap"]}</caption>
          <thead><tr>{th}</tr></thead>
          <tbody>{mois}</tbody>
        </table>
        <p class="source">{t["mois_note"]}</p>
      </div>

      <h2>{t["h_choix"]}</h2>
      <ul>{choix}</ul>
      <p>{t["p_choix"].format(u=lien("calories-1kg", l))}</p>

      <h2>{t["h_inconnu"]}</h2>
      <div class="inconnu">
        {inconnu}
      </div>

      <div class="appel-contexte">
        <div><strong>{t["appel_t"]}</strong><p>{t["appel"].format(u=U["methode"][l] + "#objectif")}</p></div>
        <a class="bouton vif" href="{U["accueil"][l]}#download">{t["telecharger"]}</a>
      </div>

      <h2>{t["sources_t"]}</h2>
      <ol class="sources">{sources}</ol>
    </div>
  </div>

  <aside class="note-page">
    <p>{t["note"]}</p>
  </aside>
</main>'''


SRC = ['Helms ER, Aragon AA, Fitschen PJ. Evidence-based recommendations for natural bodybuilding contest preparation: nutrition and supplementation. <i>Journal of the International Society of Sports Nutrition</i>, 2014; 11: 20.',
       'Hall KD et al. Quantification of the effect of energy imbalance on bodyweight. <i>The Lancet</i>, 2011; 378: 826-837.']

T = {
 'en': dict(hub='Calculators', court='How long to lose weight', surtitre='Free calculator',
  h1='How long does it take to lose weight? The maths for your pace',
  chapeau='Enter your weight and how many kilos you want to lose: the calculator gives the number of weeks at a pace of 0.5%, 0.75% or 1% of your body weight per week, the most widely used benchmarks for losing fat without losing too much muscle. The calculation runs in your browser: nothing is sent.',
  poids='Current weight (kg)', perte='Kilos to lose', rythme='Weekly pace', rythmes=['0.5%', '0.75%', '1%'],
  duree='Estimated time', flottant='Time', semaines='weeks', vide='Enter your weight and the kilos to lose to see the result.',
  soit='that is about', debut='loss in week 1',
  h_calcul='The calculation', p_calcul='Each week you lose a fixed percentage of your <em>current</em> weight. As your weight falls, the weekly loss falls too: this is more realistic than a fixed number of kilos per week.',
  formule='next week’s weight = weight × (1 − pace)', ex_aria='Examples', ex_titre='Examples (weeks, at 0.5% / 0.75% / 1% per week)',
  exemples=[('80 kg, lose 10 kg', '27 / 18 / 14'), ('70 kg, lose 5 kg', '15 / 10 / 8'), ('90 kg, lose 20 kg', '51 / 34 / 26')],
  h_10='How long to lose 10 kg?', p_10='For someone weighing 80 kg, allow about <strong>14 to 27 weeks</strong>, or three to six months, depending on the pace. At 100 kg it is quicker, because 1% of 100 kg is 1 kg a week; at 65 kg it takes longer. These times assume the deficit is kept on average, weekends included.',
  h_5='Is losing 5 kg in a month possible?', p_5='<p>For someone weighing 70 kg, losing 5 kg in four weeks takes about <strong>1.8% of body weight per week</strong>, almost double the fast pace. Some of it can come quickly at first: cutting carbs and salt makes the body shed water and glycogen, sometimes 1 to 2 kg in the first week. But that is not fat, and it comes back as soon as eating returns to normal.</p><p>For 5 kg of real loss, allow <strong>8 to 15 weeks</strong> at 70 kg. A more aggressive pace increases hunger, tiredness and the share of muscle lost.</p>',
  h_mois='How many kilos can you lose in a month?', mois_cap='Loss over 4 weeks by starting weight and pace', mois_cols=['Starting weight', '0.5%/wk', '0.75%/wk', '1%/wk'],
  mois_lignes=[['60 kg', '1.2 kg', '1.8 kg', '2.4 kg'], ['80 kg', '1.6 kg', '2.4 kg', '3.2 kg'], ['100 kg', '2.0 kg', '3.0 kg', '3.9 kg']],
  mois_note='Expected fat loss, excluding water. The first weeks often show more on the scale because of water.',
  h_choix='Which pace to choose?', choix=['<strong>0.5% per week</strong>: the easiest to keep, suited if you have little to lose or if you lift and want to keep your strength.', '<strong>0.75%</strong>: a good compromise for most people.', '<strong>1%</strong>: possible with a lot of weight to lose, but hunger and tiredness increase; protein and strength training become important to limit muscle loss.'],
  p_choix='To turn this pace into calories: 0.5 kg of fat a week corresponds to a deficit of about 550 kcal a day. The details are in the guide <a href="{u}">calories to lose 1 kg</a>.',
  h_inconnu='What the calculator does not know', inconnu=[('Your real expenditure.', 'The pace assumes your deficit is the one you think it is. If your expenditure is overestimated, loss will be slower.'), ('Breaks.', 'Holidays, celebrations or a deliberate break at maintenance lengthen the timeline, without spoiling anything.'), ('The slowdown towards the end.', 'As you lose weight you burn a little less, and the same intake gives a smaller deficit. You need to adjust your target along the way.')],
  appel_t='A pace, then a measurement', appel='In Basal you choose your goal and your pace; the app works out your calories, then corrects them every week with your real weigh-ins. Free, ad-free and no account needed. The details are on the <a href="{u}">Method</a> page.', telecharger='Download',
  sources_t='Sources', sources=SRC, note='This tool is for information only. Basal is not a medical device and does not replace advice from a health professional.'),
 'es': dict(hub='Calculadoras', court='Cuánto tiempo para perder peso', surtitre='Calculadora gratuita',
  h1='¿Cuánto tiempo se tarda en perder peso? El cálculo según tu ritmo',
  chapeau='Indica tu peso y cuántos kilos quieres perder: la calculadora da el número de semanas a un ritmo del 0,5 %, 0,75 % o 1 % de tu peso por semana, las referencias más usadas para perder grasa sin perder demasiado músculo. El cálculo se hace en tu navegador: no se envía nada.',
  poids='Peso actual (kg)', perte='Kilos a perder', rythme='Ritmo semanal', rythmes=['0,5 %', '0,75 %', '1 %'],
  duree='Duración estimada', flottant='Duración', semaines='semanas', vide='Indica tu peso y los kilos a perder para ver el resultado.',
  soit='es decir, unos', debut='pérdida la 1.ª semana',
  h_calcul='El cálculo', p_calcul='Cada semana pierdes un porcentaje fijo de tu peso <em>del momento</em>. Como tu peso baja, la pérdida semanal también baja: es más realista que un número fijo de kilos por semana.',
  formule='peso de la semana siguiente = peso × (1 − ritmo)', ex_aria='Ejemplos', ex_titre='Ejemplos (semanas, al 0,5 % / 0,75 % / 1 % por semana)',
  exemples=[('80 kg, perder 10 kg', '27 / 18 / 14'), ('70 kg, perder 5 kg', '15 / 10 / 8'), ('90 kg, perder 20 kg', '51 / 34 / 26')],
  h_10='¿Cuánto tiempo para perder 10 kg?', p_10='Para una persona de 80 kg, cuenta con unas <strong>14 a 27 semanas</strong>, es decir, de tres a seis meses, según el ritmo elegido. Con 100 kg es más corto, porque el 1 % de 100 kg es 1 kg por semana; con 65 kg es más largo. Estas duraciones suponen un déficit mantenido de media, fines de semana incluidos.',
  h_5='¿Es posible perder 5 kg en un mes?', p_5='<p>Para una persona de 70 kg, perder 5 kg en cuatro semanas exige alrededor de un <strong>1,8 % del peso por semana</strong>, casi el doble del ritmo rápido. Una parte puede llegar rápido al principio: al reducir hidratos y sal, el cuerpo suelta agua y glucógeno, a veces 1 a 2 kg la primera semana. Pero no es grasa, y vuelve en cuanto la alimentación vuelve a la normalidad.</p><p>Para 5 kg de pérdida real, cuenta más bien con <strong>8 a 15 semanas</strong> a 70 kg. Un ritmo más agresivo aumenta el hambre, el cansancio y la parte de músculo perdida.</p>',
  h_mois='¿Cuántos kilos se pueden perder en un mes?', mois_cap='Pérdida en 4 semanas según el peso inicial y el ritmo', mois_cols=['Peso inicial', '0,5 %/sem.', '0,75 %/sem.', '1 %/sem.'],
  mois_lignes=[['60 kg', '1,2 kg', '1,8 kg', '2,4 kg'], ['80 kg', '1,6 kg', '2,4 kg', '3,2 kg'], ['100 kg', '2,0 kg', '3,0 kg', '3,9 kg']],
  mois_note='Pérdida de grasa esperada, sin contar el agua. Las primeras semanas suelen marcar más en la báscula, por el agua.',
  h_choix='¿Qué ritmo elegir?', choix=['<strong>0,5 % por semana</strong>: el más fácil de mantener, adecuado si tienes poco que perder o si haces pesas y quieres mantener tus cargas.', '<strong>0,75 %</strong>: un buen equilibrio para la mayoría.', '<strong>1 %</strong>: posible con mucho peso que perder, pero aumentan el hambre y el cansancio; las proteínas y el entrenamiento de fuerza se vuelven importantes para limitar la pérdida de músculo.'],
  p_choix='Para convertir este ritmo en calorías: 0,5 kg de grasa por semana corresponde a un déficit de unas 550 kcal al día. El detalle está en la guía <a href="{u}">calorías para perder 1 kg</a>.',
  h_inconnu='Lo que la calculadora no sabe', inconnu=[('Tu gasto real.', 'El ritmo supone que tu déficit es el que crees. Si tu gasto está sobrestimado, la pérdida será más lenta.'), ('Las pausas.', 'Las vacaciones, las fiestas o una pausa voluntaria en mantenimiento alargan la duración, sin estropear nada.'), ('La ralentización al final.', 'Al perder peso gastas un poco menos, y la misma ingesta da un déficit menor. Hay que ajustar el objetivo por el camino.')],
  appel_t='Un ritmo, y después una medición', appel='En Basal eliges tu objetivo y tu ritmo; la aplicación calcula tus calorías y luego las corrige cada semana con tus pesajes reales. Gratis, sin publicidad y sin cuenta. El detalle está en la página <a href="{u}">Método</a>.', telecharger='Descargar',
  sources_t='Fuentes', sources=SRC, note='Esta herramienta es informativa. Basal no es un dispositivo médico y no sustituye el consejo de un profesional sanitario.'),
 'de': dict(hub='Rechner', court='Wie lange dauert Abnehmen', surtitre='Kostenloser Rechner',
  h1='Wie lange dauert es, abzunehmen? Die Rechnung für dein Tempo',
  chapeau='Gib dein Gewicht ein und wie viele Kilo du abnehmen willst: Der Rechner nennt die Anzahl der Wochen bei einem Tempo von 0,5 %, 0,75 % oder 1 % deines Körpergewichts pro Woche, den gängigsten Richtwerten, um Fett zu verlieren, ohne zu viel Muskulatur einzubüßen. Die Rechnung läuft in deinem Browser: Es wird nichts gesendet.',
  poids='Aktuelles Gewicht (kg)', perte='Abzunehmende Kilo', rythme='Tempo pro Woche', rythmes=['0,5 %', '0,75 %', '1 %'],
  duree='Geschätzte Dauer', flottant='Dauer', semaines='Wochen', vide='Gib dein Gewicht und die abzunehmenden Kilo ein, um das Ergebnis zu sehen.',
  soit='also etwa', debut='Verlust in Woche 1',
  h_calcul='Die Rechnung', p_calcul='Jede Woche verlierst du einen festen Prozentsatz deines <em>aktuellen</em> Gewichts. Da dein Gewicht sinkt, sinkt auch der wöchentliche Verlust: Das ist realistischer als eine feste Zahl Kilo pro Woche.',
  formule='Gewicht der nächsten Woche = Gewicht × (1 − Tempo)', ex_aria='Beispiele', ex_titre='Beispiele (Wochen, bei 0,5 % / 0,75 % / 1 % pro Woche)',
  exemples=[('80 kg, 10 kg abnehmen', '27 / 18 / 14'), ('70 kg, 5 kg abnehmen', '15 / 10 / 8'), ('90 kg, 20 kg abnehmen', '51 / 34 / 26')],
  h_10='Wie lange dauert es, 10 kg abzunehmen?', p_10='Bei 80 kg solltest du je nach Tempo mit etwa <strong>14 bis 27 Wochen</strong> rechnen, also drei bis sechs Monaten. Bei 100 kg geht es schneller, weil 1 % von 100 kg ein Kilo pro Woche ist; bei 65 kg dauert es länger. Diese Zeiten setzen voraus, dass das Defizit im Schnitt gehalten wird, Wochenenden eingeschlossen.',
  h_5='Ist es möglich, 5 kg in einem Monat abzunehmen?', p_5='<p>Bei 70 kg erfordern 5 kg in vier Wochen etwa <strong>1,8 % des Körpergewichts pro Woche</strong>, fast das Doppelte des schnellen Tempos. Ein Teil kann anfangs schnell kommen: Wer Kohlenhydrate und Salz reduziert, verliert Wasser und Glykogen, manchmal 1 bis 2 kg in der ersten Woche. Das ist aber kein Fett, und es kommt zurück, sobald die Ernährung wieder normal ist.</p><p>Für 5 kg echten Verlust rechne bei 70 kg eher mit <strong>8 bis 15 Wochen</strong>. Ein aggressiveres Tempo steigert Hunger, Müdigkeit und den Anteil verlorener Muskulatur.</p>',
  h_mois='Wie viele Kilo kann man in einem Monat abnehmen?', mois_cap='Verlust über 4 Wochen nach Startgewicht und Tempo', mois_cols=['Startgewicht', '0,5 %/Wo.', '0,75 %/Wo.', '1 %/Wo.'],
  mois_lignes=[['60 kg', '1,2 kg', '1,8 kg', '2,4 kg'], ['80 kg', '1,6 kg', '2,4 kg', '3,2 kg'], ['100 kg', '2,0 kg', '3,0 kg', '3,9 kg']],
  mois_note='Erwarteter Fettverlust ohne Wasser. In den ersten Wochen zeigt die Waage wegen des Wassers oft mehr.',
  h_choix='Welches Tempo wählen?', choix=['<strong>0,5 % pro Woche</strong>: am leichtesten durchzuhalten, passend, wenn du wenig abnehmen willst oder Krafttraining machst und deine Gewichte halten willst.', '<strong>0,75 %</strong>: ein guter Kompromiss für die meisten.', '<strong>1 %</strong>: möglich, wenn du viel abnehmen willst, aber Hunger und Müdigkeit nehmen zu; Protein und Krafttraining werden wichtig, um den Muskelabbau zu begrenzen.'],
  p_choix='Um dieses Tempo in Kalorien umzurechnen: 0,5 kg Fett pro Woche entsprechen einem Defizit von etwa 550 kcal pro Tag. Die Einzelheiten stehen im Ratgeber <a href="{u}">Kalorien für 1 kg abnehmen</a>.',
  h_inconnu='Was der Rechner nicht weiß', inconnu=[('Deinen tatsächlichen Verbrauch.', 'Das Tempo setzt voraus, dass dein Defizit dem entspricht, was du glaubst. Ist dein Verbrauch überschätzt, geht der Verlust langsamer.'), ('Pausen.', 'Urlaub, Feiertage oder eine bewusste Pause auf Erhaltungsniveau verlängern die Dauer, ohne etwas zu verderben.'), ('Die Verlangsamung gegen Ende.', 'Wenn du abnimmst, verbrauchst du etwas weniger, und dieselbe Zufuhr ergibt ein kleineres Defizit. Du musst dein Ziel unterwegs anpassen.')],
  appel_t='Ein Tempo, dann eine Messung', appel='In Basal wählst du dein Ziel und dein Tempo; die App berechnet deine Kalorien und korrigiert sie jede Woche mit deinen echten Wiegungen. Kostenlos, werbefrei und ohne Konto. Die Einzelheiten stehen auf der Seite <a href="{u}">Methode</a>.', telecharger='Herunterladen',
  sources_t='Quellen', sources=SRC, note='Dieses Tool dient nur der Information. Basal ist kein Medizinprodukt und ersetzt nicht den Rat medizinischen Fachpersonals.'),
}

META = {
 'en': ('How long to lose weight? Calculator by pace', 'How long does it take to lose 5, 10 or 20 kg? Free calculator at 0.5%, 0.75% or 1% of body weight per week, with the maths and examples. Nothing is sent.', 'en-GB',
        'Enter your weight and the kilos to lose to see the result.', 'Check the values: weight from 35 to 300 kg, at least 1 kg to lose, and a target weight above 30 kg.', ' months'),
 'es': ('¿Cuánto tiempo para perder peso? Calculadora', '¿Cuánto se tarda en perder 5, 10 o 20 kg? Calculadora gratuita al 0,5 %, 0,75 % o 1 % del peso por semana, con el cálculo y ejemplos. No se envía nada.', 'es-ES',
        'Indica tu peso y los kilos a perder para ver el resultado.', 'Revisa los valores: peso de 35 a 300 kg, al menos 1 kg a perder y un peso final por encima de 30 kg.', ' meses'),
 'de': ('Wie lange dauert Abnehmen? Rechner nach Tempo', 'Wie lange dauert es, 5, 10 oder 20 kg abzunehmen? Kostenloser Rechner bei 0,5 %, 0,75 % oder 1 % des Gewichts pro Woche, mit Rechnung und Beispielen.', 'de-DE',
        'Gib dein Gewicht und die abzunehmenden Kilo ein, um das Ergebnis zu sehen.', 'Prüfe die Werte: Gewicht von 35 bis 300 kg, mindestens 1 kg abzunehmen und ein Zielgewicht über 30 kg.', ' Monate'),
}

FR_VIDE = 'Renseigne ton poids et les kilos à perdre pour voir le résultat.'
FR_ERREUR = 'Vérifie les valeurs : poids de 35 à 300 kg, au moins 1 kg à perdre, et un poids d’arrivée au-dessus de 30 kg.'

PAGES = {}
for l, t in T.items():
    title, desc, loc, vide, erreur, mois = META[l]
    assert len(title) <= 60 and len(desc) <= 155, (l, len(title), len(desc))
    PAGES[l] = {'slug': U[C][l],
                'tete': dict(title=title, description=desc, og_title=title, og_description=desc, locale=L[l]['locale']),
                'main': main(l, t),
                'script': [("'fr-FR'", f"'{loc}'"), (FR_VIDE, vide), (FR_ERREUR, erreur), ("' mois'", f"'{mois}'")],
                'ld': ld(t['h1'], U[C][l], desc, l, U['accueil'][l], L[l]['accueil'], U['calculateurs'][l], t['hub'], t['court'])}
