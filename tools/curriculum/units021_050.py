from .core import gaps, meanings, explicit, clauses, LESSONS, NOUN_TYPES, question

gaps(21, 'den|dem|der|das|die|einen|einem|einer', """
Wir gehen durch ___ Park. (bestimmter Artikel)|den|The preposition 'durch' takes the accusative. 'der Park' is masculine singular, so the definite article is 'den'.
Sie kauft Blumen für ___ Nachbarin. (bestimmter Artikel)|die|The preposition 'für' takes the accusative. 'die Nachbarin' is feminine singular, so the definite article is 'die'.
Ohne ___ Führerschein darf er nicht fahren. (bestimmter Artikel)|den|The preposition 'ohne' takes the accusative. 'der Führerschein' is masculine singular, so the definite article is 'den'.
Der Ball fliegt gegen ___ Fenster. (bestimmter Artikel)|das|The preposition 'gegen' takes the accusative. 'das Fenster' is neuter singular, so the definite article is 'das'.
Wir laufen um ___ Gebäude. (bestimmter Artikel)|das|The preposition 'um' takes the accusative. 'das Gebäude' is neuter singular, so the definite article is 'das'.
Das Geschenk ist für ___ Kollegen. (unbestimmter Artikel)|einen|The preposition 'für' takes the accusative. 'der Kollege' is masculine singular, so the indefinite article is 'einen'.
Sie fährt gegen ___ Baum.|den|The preposition 'gegen' takes the accusative. 'der Baum' is masculine singular, so the definite article is 'den'.
Er kommt ohne ___ Tasche. (bestimmter Artikel)|die|The preposition 'ohne' takes the accusative. 'die Tasche' is feminine singular, so the definite article is 'die'.
Wir gehen durch ___ Tunnel. (bestimmter Artikel)|den|The preposition 'durch' takes the accusative. 'der Tunnel' is masculine singular, so the definite article is 'den'.
Das ist für ___ Kind. (bestimmter Artikel)|das|The preposition 'für' takes the accusative. 'das Kind' is neuter singular, so the definite article is 'das'.
Die Sitzung dauert bis ___ nächsten Freitag. (bestimmter Artikel)|den|The time expression after 'bis' is accusative. 'der Freitag' is masculine singular, so the requested definite article is 'den'.
Sie kämpfen gegen ___ Lärm. (bestimmter Artikel)|den|The preposition 'gegen' takes the accusative. 'der Lärm' is masculine singular, so the definite article is 'den'.
Er geht ohne ___ Mantel hinaus. (unbestimmter Artikel)|einen|The preposition 'ohne' takes the accusative. 'der Mantel' is masculine singular, so the indefinite article is 'einen'.
Wir sitzen um ___ Tisch. (bestimmter Artikel)|den|The preposition 'um' takes the accusative. 'der Tisch' is masculine singular, so the definite article is 'den'.
Die Reise führt durch ___ Schweiz. (bestimmter Artikel)|die|The preposition 'durch' takes the accusative. 'die Schweiz' is feminine singular, so the definite article is 'die'.
Ich bezahle für ___ Kaffee. (bestimmter Artikel)|den|The preposition 'für' takes the accusative. 'der Kaffee' is masculine singular, so the definite article is 'den'.
Das Auto fährt gegen ___ Mauer. (unbestimmter Artikel)|eine|The preposition 'gegen' takes the accusative. 'die Mauer' is feminine singular, so the indefinite article is 'eine'.
Die Gruppe geht um ___ See. (bestimmter Artikel)|den|The preposition 'um' takes the accusative. 'der See' is masculine singular, so the definite article is 'den'.
Ohne ___ Genehmigung geht es nicht. (bestimmter Artikel)|die|The preposition 'ohne' takes the accusative. 'die Genehmigung' is feminine singular, so the definite article is 'die'.
Wir brauchen Zeit für ___ Gespräch. (bestimmter Artikel)|das|The preposition 'für' takes the accusative. 'das Gespräch' is neuter singular, so the definite article is 'das'.
""")

gaps(22, 'dem|der|den|die|das|einem|einer|einen', """
Sie kommt aus ___ Büro. (bestimmter Artikel)|dem|The preposition 'aus' takes the dative. 'das Büro' is neuter singular, so the definite article is 'dem'.
Wir fahren mit ___ Fähre. (bestimmter Artikel)|der|The preposition 'mit' takes the dative. 'die Fähre' is feminine singular, so the definite article is 'der'.
Er wohnt bei ___ Bruder.|dem|The preposition 'bei' takes the dative. 'der Bruder' is masculine singular, so the definite article is 'dem'.
Ich gehe zu ___ Apotheke. (bestimmter Artikel)|der|The preposition 'zu' takes the dative. 'die Apotheke' is feminine singular, so the definite article is 'der'.
Das Paket ist von ___ Verlag. (bestimmter Artikel)|dem|The preposition 'von' takes the dative. 'der Verlag' is masculine singular, so the definite article is 'dem'.
Seit ___ Ausbildung arbeitet sie hier. (bestimmter Artikel)|der|The preposition 'seit' takes the dative. 'die Ausbildung' is feminine singular, so the definite article is 'der'.
Außer ___ Lehrerin ist niemand da. (bestimmter Artikel)|der|The preposition 'außer' takes the dative. 'die Lehrerin' is feminine singular, so the definite article is 'der'.
Die Bank liegt gegenüber ___ Rathaus. (bestimmter Artikel)|dem|The preposition 'gegenüber' takes the dative. 'das Rathaus' is neuter singular, so the definite article is 'dem'.
Nach ___ Essen gehen wir spazieren. (bestimmter Artikel)|dem|The preposition 'nach' takes the dative. 'das Essen' is neuter singular, so the definite article is 'dem'.
Wir sprechen mit ___ Gästen. (bestimmter Artikel)|den|The preposition 'mit' takes the dative. 'die Gäste' is plural, so the definite article is 'den'.
Sie fährt zu ___ Eltern. (bestimmter Artikel)|den|The preposition 'zu' takes the dative. 'die Eltern' is plural, so the definite article is 'den'.
Er kommt aus ___ kleinen Dorf. (unbestimmter Artikel)|einem|The preposition 'aus' takes the dative. 'das Dorf' is neuter singular, so the indefinite article is 'einem'.
Bei ___ Prüfung war sie ruhig. (bestimmter Artikel)|der|The preposition 'bei' takes the dative. 'die Prüfung' is feminine singular, so the definite article is 'der'.
Das Hotel liegt ___ Bahnhof gegenüber.|dem|The preposition 'gegenüber' takes the dative. 'der Bahnhof' is masculine singular, so the definite article is 'dem'.
Ich fahre mit ___ Freund. (unbestimmter Artikel)|einem|The preposition 'mit' takes the dative. 'der Freund' is masculine singular, so the indefinite article is 'einem'.
Seit ___ Woche regnet es. (unbestimmter Artikel)|einer|The preposition 'seit' takes the dative. 'die Woche' is feminine singular, so the indefinite article is 'einer'.
Von ___ Kollegen habe ich viel gelernt. (Plural; bestimmter Artikel)|den|The preposition 'von' takes the dative. 'die Kollegen' is plural, so the definite article is 'den'.
Nach ___ Konzert treffen wir uns. (bestimmter Artikel)|dem|The preposition 'nach' takes the dative. 'das Konzert' is neuter singular, so the definite article is 'dem'.
Außer ___ Kind sind alle müde.|dem|The preposition 'außer' takes the dative. 'das Kind' is neuter singular, so the definite article is 'dem'.
Wir wohnen gegenüber ___ Schule. (bestimmter Artikel)|der|The preposition 'gegenüber' takes the dative. 'die Schule' is feminine singular, so the definite article is 'der'.
""")

gaps(23, 'seit|vor|in|bis', """
Ich wohne ___ drei Jahren hier und bleibe noch. (andauernd)|seit
Sie ist ___ zwei Tagen angekommen. (Vergangenheit)|vor
Wir fahren ___ einer Woche ab. (Zukunft)|in
Er arbeitet ___ Januar in dieser Firma. (noch immer)|seit
Der Kurs begann ___ einem Monat. (Vergangenheit)|vor
Die Prüfung findet ___ zwei Monaten statt. (Zukunft)|in
Ich warte ___ einer Stunde; sie ist noch nicht da.|seit
Wir haben uns ___ zehn Minuten getroffen. (Vergangenheit)|vor
Der Bus kommt ___ fünf Minuten. (Zukunft)|in
Sie lernt ___ ihrem Umzug täglich Deutsch. (noch immer)|seit
Die Rechnung wurde ___ drei Wochen bezahlt.|vor
Das Geschäft öffnet ___ einer halben Stunde. (Zukunft)|in
Er ist ___ Montag krank und liegt noch im Bett.|seit
___ zwei Jahren habe ich mein Abitur gemacht.|Vor|Vor marks a completed event two years ago; capitalize it at the sentence start.
Wir ziehen ___ einem Jahr um. (Zukunft)|in
Ich kenne sie ___ meiner Ausbildung. (bis heute)|seit
Sie hat ___ einer Stunde angerufen.|vor
Die Reparatur beginnt ___ drei Tagen. (Zukunft)|in
___ gestern funktioniert der Aufzug nicht. (weiterhin)|Seit|Seit introduces the starting point of an ongoing state; capitalize it here.
Der Aufenthalt endet ___ vier Wochen. (von heute aus)|in
""", {'seit': 'Seit marks an interval or starting point that continues into the present.', 'vor': 'Vor locates a completed event a stated distance before now.', 'in': 'In locates the event a stated distance after now.', 'bis': 'Bis marks an endpoint.'})

gaps(24, 'für|bis|ab|seit|an', """
Ich miete das Zimmer ___ drei Monate. (geplante Dauer)|für
Die Praxis bleibt ___ Freitag geschlossen. (Endpunkt)|bis
___ Montag gilt der neue Fahrplan. (Start)|Ab|Ab marks the point when the new timetable starts; it is capitalized initially.
Von neun ___ zwölf ist das Büro offen.|bis
Vom ersten Juni ___ ist die Garage frei.|an
Sie ist ___ zwei Wochen im Urlaub. (geplante Dauer)|für
Wir warten ___ morgen. (Endpunkt)|bis
___ nächster Woche arbeite ich hier. (Beginn)|Ab|Ab identifies the beginning of the new working arrangement.
Von April ___ September ist das Bad geöffnet.|bis
Von diesem Tag ___ war alles anders.|an
Der Vertrag gilt ___ ein Jahr. (vereinbarte Dauer)|für
Die Anmeldung ist ___ zum 15. Mai möglich.|bis
___ sofort ist der Eintritt kostenlos. (Start)|Ab|Ab sofort means starting immediately, rather than an elapsed duration.
Vom nächsten Monat ___ zahle ich weniger.|an
Wir bleiben ___ eine Nacht. (geplant)|für
Sie arbeitet von Montag ___ Donnerstag.|bis
Der Kredit läuft ___ fünf Jahre. (vereinbart)|für
Die Frist läuft ___ Ende Oktober. (Ende)|bis
Von heute ___ komme ich pünktlich.|an
Der Ausweis wird ___ zehn Jahre ausgestellt. (Gültigkeitsdauer)|für
""", {'für':'Für marks the intended or agreed duration.', 'bis':'Bis identifies the endpoint; bis zu is used before a determiner such as zum.', 'ab':'Ab marks the starting boundary.', 'seit':'Seit would describe a period continuing from the past.', 'an':'The frame von/vom … an emphasizes the starting point.'})

gaps(25, 'des|der|dem|den|die|das', """
Während ___ Kurses bleibt das Handy aus.|des|In formal written German, 'während' takes the genitive here. 'der Kurs' is masculine singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Während ___ Prüfung darf man nicht sprechen.|der|In formal written German, 'während' takes the genitive here. 'die Prüfung' is feminine singular, so the definite article is 'der'.
Während ___ Gesprächs mache ich Notizen.|des|In formal written German, 'während' takes the genitive here. 'das Gespräch' is neuter singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Während ___ Ferien ist die Schule leer. (Plural)|der|In formal written German, 'während' takes the genitive here. 'die Ferien' is plural, so the definite article is 'der'.
Während ___ Vortrags hört er aufmerksam zu.|des|In formal written German, 'während' takes the genitive here. 'der Vortrag' is masculine singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Während ___ Reise lesen wir viel.|der|In formal written German, 'während' takes the genitive here. 'die Reise' is feminine singular, so the definite article is 'der'.
Während ___ Essens klingelt das Telefon.|des|In formal written German, 'während' takes the genitive here. 'das Essen' is neuter singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Während ___ Arbeiten ist der Weg gesperrt. (Plural)|der|In formal written German, 'während' takes the genitive here. 'die Arbeiten' is plural, so the definite article is 'der'.
Während ___ Aufenthalts besuchen wir das Museum.|des|In formal written German, 'während' takes the genitive here. 'der Aufenthalt' is masculine singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Während ___ Ausbildung wohnt sie zu Hause.|der|In formal written German, 'während' takes the genitive here. 'die Ausbildung' is feminine singular, so the definite article is 'der'.
Während ___ Festes regnet es.|des|In formal written German, 'während' takes the genitive here. 'das Fest' is neuter singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Während ___ Verhandlungen gibt es Kaffee. (Plural)|der|In formal written German, 'während' takes the genitive here. 'die Verhandlungen' is plural, so the definite article is 'der'.
Während ___ Streiks fahren keine Busse.|des|In formal written German, 'während' takes the genitive here. 'der Streik' is masculine singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Während ___ Beratung stellen wir Fragen.|der|In formal written German, 'während' takes the genitive here. 'die Beratung' is feminine singular, so the definite article is 'der'.
Während ___ Gewitters bleiben wir drinnen.|des|In formal written German, 'während' takes the genitive here. 'das Gewitter' is neuter singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Während ___ Öffnungszeiten ist jemand erreichbar. (Plural)|der|In formal written German, 'während' takes the genitive here. 'die Öffnungszeiten' is plural, so the definite article is 'der'.
Während ___ Besuchs sprechen wir Deutsch.|des|In formal written German, 'während' takes the genitive here. 'der Besuch' is masculine singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Während ___ Pause gehe ich hinaus.|der|In formal written German, 'während' takes the genitive here. 'die Pause' is feminine singular, so the definite article is 'der'.
Während ___ Spiels bleibt er ruhig.|des|In formal written German, 'während' takes the genitive here. 'das Spiel' is neuter singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Während ___ Sitzungen bleibt die Tür zu. (Plural)|der|In formal written German, 'während' takes the genitive here. 'die Sitzungen' is plural, so the definite article is 'der'.
""")

# Complete noun-phrase paradigms, with five lexical contexts in four cases.
adjectives = [
    ('Mitarbeiter','m','freundlich','Mitarbeiter','Mitarbeitern'),
    ('Wohnung','f','ruhig','Wohnungen','Wohnungen'),
    ('Gerät','n','modern','Geräte','Geräten'),
    ('Kollege','m','neu','Kollegen','Kollegen'),
    ('Angebot','n','günstig','Angebote','Angeboten'),
]
for unit in (26, 27):
    for noun, gender, stem, plural, datplural in adjectives:
        noun_acc = 'Kollegen' if noun == 'Kollege' else noun
        if unit == 26:
            forms = [
                (f"{'Der' if gender=='m' else 'Die' if gender=='f' else 'Das'} ___ {noun} ist hier.", 'e', noun, gender, 'nominative', 'the definite article'),
                (f"Ich suche {'den' if gender=='m' else 'die' if gender=='f' else 'das'} ___ {noun_acc}.", 'en' if gender=='m' else 'e', noun_acc, gender, 'accusative', 'the definite article'),
                (f"Mit {'der' if gender=='f' else 'dem'} ___ {noun_acc} bin ich zufrieden.", 'en', noun_acc, gender, 'dative', 'the definite article'),
                (f"Mit den ___ {datplural} bin ich zufrieden.", 'en', datplural, 'p', 'dative', 'the definite article'),
            ]
        else:
            forms = [
                (f"{'Eine' if gender=='f' else 'Ein'} ___ {noun} ist hier.", {'m':'er','f':'e','n':'es'}[gender], noun, gender, 'nominative', 'the indefinite article'),
                (f"Ich suche {'einen' if gender=='m' else 'eine' if gender=='f' else 'ein'} ___ {noun_acc}.", {'m':'en','f':'e','n':'es'}[gender], noun_acc, gender, 'accusative', 'the indefinite article'),
                (f"Mit {'meiner' if gender=='f' else 'meinem'} ___ {noun_acc} bin ich zufrieden.", 'en', noun_acc, gender, 'dative', 'a possessive determiner'),
                (f"Meine ___ {plural} sind hier.", 'en', plural, 'p', 'nominative', 'a possessive determiner'),
            ]
        for prompt, ending, head, head_gender, case, determiner in forms:
            correct = stem + ending
            wrong = [stem + e for e in ['e','en','er','es','em'] if e != ending][:3]
            why = (f"'{head}' is {NOUN_TYPES[head_gender]} here. In the {case} after {determiner}, "
                   f"the adjective takes '-{ending}', giving '{correct}'.")
            LESSONS.setdefault(unit, []).append(question(prompt, correct, wrong, why, 'Complete the adjective.'))

gaps(28, 'frischer|frische|frisches|frischen|frischem', """
___ Kaffee steht bereit. (Nominativ)|Frischer|'der Kaffee' is masculine singular. In the nominative with no article, the adjective takes '-er', giving 'Frischer'.
Wir trinken ___ Kaffee. (Akkusativ)|frischen|'der Kaffee' is masculine singular. In the accusative with no article, the adjective takes '-en', giving 'frischen'.
Mit ___ Kaffee beginnt der Tag. (Dativ)|frischem|'der Kaffee' is masculine singular. In the dative with no article, the adjective takes '-em', giving 'frischem'.
___ Milch ist im Kühlschrank. (Nominativ)|Frische|'die Milch' is feminine singular. In the nominative with no article, the adjective takes '-e', giving 'Frische'.
Ich kaufe ___ Milch. (Akkusativ)|frische|'die Milch' is feminine singular. In the accusative with no article, the adjective takes '-e', giving 'frische'.
Mit ___ Milch schmeckt es besser. (Dativ)|frischer|'die Milch' is feminine singular. In the dative with no article, the adjective takes '-er', giving 'frischer'.
___ Brot liegt auf dem Tisch. (Nominativ)|Frisches|'das Brot' is neuter singular. In the nominative with no article, the adjective takes '-es', giving 'Frisches'.
Wir essen ___ Brot. (Akkusativ)|frisches|'das Brot' is neuter singular. In the accusative with no article, the adjective takes '-es', giving 'frisches'.
Mit ___ Brot ist die Suppe gut. (Dativ)|frischem|'das Brot' is neuter singular. In the dative with no article, the adjective takes '-em', giving 'frischem'.
___ Blumen stehen am Fenster. (Plural)|Frische|'die Blumen' is plural. In the nominative with no article, the adjective takes '-e', giving 'Frische'.
Ich kaufe ___ Blumen. (Akkusativ Plural)|frische|'die Blumen' is plural. In the accusative with no article, the adjective takes '-e', giving 'frische'.
Mit ___ Blumen schmückt sie den Raum. (Dativ Plural)|frischen|'die Blumen' is plural. In the dative with no article, the adjective takes '-en', giving 'frischen'.
Wir bieten ___ Gemüse an. (Akkusativ)|frisches|'das Gemüse' is neuter singular. In the accusative with no article, the adjective takes '-es', giving 'frisches'.
Sie kocht mit ___ Gemüse. (Dativ)|frischem|'das Gemüse' is neuter singular. In the dative with no article, the adjective takes '-em', giving 'frischem'.
___ Käse riecht gut. (Nominativ)|Frischer|'der Käse' is masculine singular. In the nominative with no article, the adjective takes '-er', giving 'Frischer'.
Wir kaufen ___ Käse. (Akkusativ)|frischen|'der Käse' is masculine singular. In the accusative with no article, the adjective takes '-en', giving 'frischen'.
Mit ___ Käse schmeckt die Pizza besser. (Dativ)|frischem|'der Käse' is masculine singular. In the dative with no article, the adjective takes '-em', giving 'frischem'.
___ Äpfel sind angekommen. (Plural)|Frische|'die Äpfel' is plural. In the nominative with no article, the adjective takes '-e', giving 'Frische'.
Die Lieferung enthält ___ Äpfel. (Akkusativ Plural)|frische|'die Äpfel' is plural. In the accusative with no article, the adjective takes '-e', giving 'frische'.
Der Saft besteht aus ___ Äpfeln. (Dativ Plural)|frischen|'die Äpfel' is plural. In the dative with no article, the adjective takes '-en', giving 'frischen'.
""")

comparatives = [
 ('schnell','schneller'),('langsam','langsamer'),('klein','kleiner'),('groß','größer'),
 ('alt','älter'),('jung','jünger'),('warm','wärmer'),('kalt','kälter'),('kurz','kürzer'),
 ('lang','länger'),('hoch','höher'),('teuer','teurer'),('dunkel','dunkler'),('nah','näher'),
 ('gut','besser'),('viel','mehr'),('gern','lieber'),('billig','billiger'),('ruhig','ruhiger'),('einfach','einfacher')]
for stem, comparative in comparatives:
    prompt = f"Vergleich mit als: {stem} → ___"
    wrong = [stem, f'am {stem}sten', stem + 'est']
    LESSONS.setdefault(29, []).append(question(prompt, comparative, wrong,
        f"The comparative of '{stem}' is '{comparative}'; als introduces the unequal comparison.", 'Choose the comparative form.'))

gaps(30, 'schnellere|schnelleren|schnellerer|schnelleres|schnellsten|schnellste|schnellstes|schnellster', """
Der ___ Zug fährt schon ab. (Komparativ)|schnellere|'der Zug' is masculine singular. In the nominative with a definite article, the adjective takes '-e', giving 'schnellere'.
Ich nehme den ___ Zug. (Komparativ)|schnelleren|'der Zug' is masculine singular. In the accusative with a definite article, the adjective takes '-en', giving 'schnelleren'.
Mit dem ___ Zug spare ich Zeit. (Komparativ)|schnelleren|'der Zug' is masculine singular. In the dative with a definite article, the adjective takes '-en', giving 'schnelleren'.
Ein ___ Zug wäre besser. (Komparativ)|schnellerer|'der Zug' is masculine singular. In the nominative with an indefinite article, the adjective takes '-er', giving 'schnellerer'.
Wir suchen ein ___ Verkehrsmittel. (Komparativ)|schnelleres|'das Verkehrsmittel' is neuter singular. In the accusative with an indefinite article, the adjective takes '-es', giving 'schnelleres'.
Die ___ Verbindung ist teurer. (Komparativ)|schnellere|'die Verbindung' is feminine singular. In the nominative with a definite article, the adjective takes '-e', giving 'schnellere'.
Ich wähle eine ___ Verbindung. (Komparativ)|schnellere|'die Verbindung' is feminine singular. In the accusative with an indefinite article, the adjective takes '-e', giving 'schnellere'.
Wir fahren mit einer ___ Verbindung. (Komparativ)|schnelleren|'die Verbindung' is feminine singular. In the dative with an indefinite article, the adjective takes '-en', giving 'schnelleren'.
Das ___ Auto steht dort. (Komparativ)|schnellere|'das Auto' is neuter singular. In the nominative with a definite article, the adjective takes '-e', giving 'schnellere'.
Ich wünsche mir ___ Züge. (ohne Artikel; Komparativ)|schnellere|'die Züge' is plural. In the accusative with no article, the adjective takes '-lere', giving 'schnellere'.
Der ___ Zug gewinnt den Vergleich. (Superlativ)|schnellste|'der Zug' is masculine singular. In the nominative with a definite article, the adjective takes '-e', giving 'schnellste'.
Ich nehme den ___ Zug. (Superlativ)|schnellsten|'der Zug' is masculine singular. In the accusative with a definite article, the adjective takes '-en', giving 'schnellsten'.
Mit dem ___ Zug bin ich früher da. (Superlativ)|schnellsten|'der Zug' is masculine singular. In the dative with a definite article, the adjective takes '-en', giving 'schnellsten'.
Die ___ Verbindung kostet mehr. (Superlativ)|schnellste|'die Verbindung' is feminine singular. In the nominative with a definite article, the adjective takes '-e', giving 'schnellste'.
Das ___ Fahrzeug steht vorne. (Superlativ)|schnellste|'das Fahrzeug' is neuter singular. In the nominative with a definite article, the adjective takes '-e', giving 'schnellste'.
Die ___ Züge halten hier nicht. (Superlativ)|schnellsten|'die Züge' is plural. In the nominative with a definite article, the adjective takes '-en', giving 'schnellsten'.
Wir nehmen die ___ Verbindung. (Superlativ)|schnellste|'die Verbindung' is feminine singular. In the accusative with a definite article, the adjective takes '-e', giving 'schnellste'.
Mit den ___ Zügen dauert es eine Stunde. (Superlativ)|schnellsten|'die Züge' is plural. In the dative with a definite article, the adjective takes '-en', giving 'schnellsten'.
Sein ___ Auto steht in der Garage. (Superlativ)|schnellstes|'das Auto' is neuter singular. In the nominative with a possessive determiner, the adjective takes '-es', giving 'schnellstes'.
Ihr ___ Zug fährt um acht. (Superlativ; Nominativ Singular)|schnellster|'der Zug' is masculine singular. In the nominative with a possessive determiner, the adjective takes '-er', giving 'schnellster'.
""")

gaps(31, 'wie|als|dass|ob', """
Der Kurs ist genauso interessant ___ der vorige.|wie
Mein Zimmer ist größer ___ deins.|als
Sie fährt ebenso schnell ___ ihr Bruder.|wie
Dieser Weg ist nicht so lang ___ der andere.|wie
Heute ist es wärmer ___ gestern.|als
Die Miete ist so hoch ___ früher.|wie
Er arbeitet genauso sorgfältig ___ du.|wie
Ich trinke lieber Tee ___ Kaffee.|als
Der neue Bus ist ebenso bequem ___ der alte.|wie
Die Prüfung war leichter ___ erwartet.|als
Das Essen ist nicht so teuer ___ im Hotel.|wie
Wir haben genauso viel Zeit ___ ihr.|wie
Sie ist älter ___ ich.|als
Er spricht ebenso deutlich ___ die Lehrerin.|wie
Das Dach ist höher ___ das Nachbardach.|als
Die Wohnung ist so hell ___ unsere.|wie
Ich habe weniger Geld ___ du.|als
Die Fahrt dauert genauso lange ___ gestern.|wie
Das Angebot ist günstiger ___ das andere.|als
Die Aufgaben sind nicht so schwierig ___ gedacht.|wie
""", {'wie':'Equality with so, genauso or ebenso uses wie, including negated equality.', 'als':'A comparative such as größer, mehr or lieber takes als.', 'dass':'Dass introduces a content clause, not this comparison.', 'ob':'Ob introduces an indirect yes/no question, not this comparison.'})

# Everyday clause contexts, explicitly inflected; no machine translation or inflection guesses.
basic_contexts = """
Ich bleibe zu Hause,|ich|krank|bin|sein
Wir nehmen den Bus,|das Auto|kaputt|ist|sein
Sie lernt viel,|sie|morgen eine Prüfung|hat|haben
Er ruft an,|er|eine Auskunft|braucht|brauchen
Ich gehe früh ins Bett,|ich|sehr müde|bin|sein
Wir warten,|der Zug|noch nicht da|ist|sein
Sie nimmt eine Jacke mit,|es|draußen kalt|ist|sein
Er spart Geld,|er|ein Fahrrad kaufen|möchte|möchten
Ich esse etwas,|ich|Hunger|habe|haben
Wir fahren nicht,|es|stark|regnet|regnen
Sie fragt nach,|sie|die Erklärung nicht|versteht|verstehen
Er nimmt Urlaub,|er|sich erholen|will|wollen
Ich bin froh,|du|rechtzeitig gekommen|bist|sein
Wir sind spät dran,|wir|lange gearbeitet|haben|haben
Sie bleibt im Büro,|sie|den Bericht schreiben|muss|müssen
Er sucht ein Zimmer,|er|nach Köln gezogen|ist|sein
Ich nehme das Rad,|der Weg|kurz|ist|sein
Wir kaufen Brot,|wir|keines mehr|haben|haben
Sie macht eine Pause,|ihr|der Kopf|wehtut|wehtun
Er geht zum Arzt,|er|sich verletzt|hat|haben
"""
clauses(32, 'weil', basic_contexts)
clauses(33, 'wenn', """
Wir gehen spazieren,|das Wetter|morgen schön|ist|sein
Ich helfe dir,|du|meine Hilfe|brauchst|brauchen
Wir kommen mit,|wir|Zeit|haben|haben
Du bestehst die Prüfung,|du|regelmäßig|lernst|lernen
Ich kaufe das Rad,|es|nicht zu teuer|ist|sein
Wir rufen an,|der Zug|Verspätung|hat|haben
Du kannst bleiben,|du|noch arbeiten|möchtest|möchten
Ich öffne das Fenster,|es|dir zu warm|ist|sein
Wir nehmen ein Taxi,|der Bus|nicht mehr|fährt|fahren
Sie hilft uns,|wir|sie|fragen|fragen
Ich schicke die Datei,|der Computer|wieder|funktioniert|funktionieren
Wir buchen die Reise,|wir|genug Geld|haben|haben
Ich komme früher,|du|mich|abholst|abholen
Er nimmt teil,|er|die Gebühr bezahlt|hat|haben
Wir fahren los,|alle|eingestiegen|sind|sein
Du darfst gehen,|du|fertig|bist|sein
Ich reserviere einen Tisch,|ihr|mitkommen|wollt|wollen
Wir machen die Arbeit,|sie|dringend|ist|sein
Ich unterschreibe,|ich|alles verstanden|habe|haben
Du bekommst Bescheid,|sich|der Termin|ändert|ändern
""")

gaps(34, 'wenn|wann|als|ob', """
Immer ___ ich Spätschicht habe, nehme ich den Bus.|wenn
___ beginnt morgen der Kurs? (direkte Frage)|Wann|Wann asks for a time; it does not introduce a repeated occasion.
Jedes Mal, ___ es regnet, bleiben wir drinnen.|wenn
___ ich morgen Zeit habe, besuche ich dich.|Wenn|A present/future occasion uses wenn, capitalized initially.
Ich weiß nicht, ___ der Zug abfährt. (Uhrzeit)|wann
Immer ___ wir Urlaub haben, fahren wir ans Meer.|wenn
Sag mir, ___ du Geburtstag hast. (Datum)|wann
___ die Kinder krank sind, arbeitet sie zu Hause. (regelmäßig)|Wenn|Repeated situations take wenn; initial capitalization is required.
Jeden Abend, ___ er nach Hause kommt, kocht er.|wenn
___ hast du heute Feierabend? (Frage)|Wann|Wann asks at what time an event occurs.
Immer ___ sie in Berlin ist, besucht sie uns.|wenn
Ich möchte wissen, ___ die Prüfung stattfindet. (Termin)|wann
___ wir uns sehen, sprechen wir Deutsch. (jedes Mal)|Wenn|Wenn introduces a repeated temporal occasion.
Sag bitte, ___ die Ferien anfangen. (Datum)|wann
Jedes Mal, ___ ich anrufe, ist besetzt.|wenn
___ kommt der nächste Bus? (Frage)|Wann|Use wann to ask for a particular time.
Immer ___ die Sonne scheint, öffnet er das Fenster.|wenn
___ du später kommst, bin ich zu Hause. (zukünftig)|Wenn|A future temporal occasion uses wenn.
Ich weiß, ___ der Laden öffnet. (Uhrzeit)|wann
Jeden Sonntag, ___ wir frühstücken, hören wir Radio.|wenn
""", {'wenn':'Wenn introduces a repeated occasion or a present/future temporal situation.', 'wann':'Wann asks for the time of an event, directly or indirectly.', 'als':'Als would introduce a single past occasion, not the repeated situation here.', 'ob':'Ob asks whether something happens, not when.'})

clauses(35, 'dass', """
Ich glaube,|der Kurs|morgen|beginnt|beginnen
Sie sagt,|sie|heute keine Zeit|hat|haben
Wir wissen,|der Bus|später|kommt|kommen
Er hofft,|die Prüfung|nicht zu schwer|ist|sein
Ich finde,|du|sehr gut|sprichst|sprechen
Sie merkt,|ihr|der Schlüssel|fehlt|fehlen
Wir denken,|die Wohnung|zu teuer|ist|sein
Er erklärt,|er|noch warten|muss|müssen
Ich höre,|ihr|nach Hamburg gezogen|seid|sein
Sie glaubt,|wir|die Rechnung bezahlt|haben|haben
Wir hoffen,|das Wetter|besser|wird|werden
Er sagt,|er|morgen mitkommen|kann|können
Ich weiß,|du|viel gearbeitet|hast|haben
Sie findet,|die Aufgabe|leicht|ist|sein
Wir merken,|die Kinder|müde|sind|sein
Er behauptet,|er|nichts gesehen|hat|haben
Ich hoffe,|die Reparatur|nicht lange|dauert|dauern
Sie erzählt,|sie|einen neuen Beruf|lernt|lernen
Wir wissen,|der Vertrag|noch|gilt|gelten
Er verspricht,|er|pünktlich|kommt|kommen
""")

clauses(36, 'ob', """
Ich frage,|noch|Plätze frei|sind|sein
Sie weiß nicht,|der Zug|pünktlich|kommt|kommen
Wir prüfen,|die Rechnung|richtig|ist|sein
Er möchte wissen,|du|Zeit|hast|haben
Ich bin unsicher,|das Geschäft|heute|öffnet|öffnen
Sie fragt nach,|wir|schon bezahlt|haben|haben
Wir wissen nicht,|er|mitkommen|kann|können
Er prüft,|die Tür|geschlossen|ist|sein
Ich frage mich,|sie|den Brief erhalten|hat|haben
Sie möchte wissen,|das Hotel|noch Zimmer|hat|haben
Wir fragen,|ihr|morgen|arbeitet|arbeiten
Er weiß nicht,|die Kinder|schon schlafen|wollen|wollen
Ich prüfe,|der Drucker|wieder|funktioniert|funktionieren
Sie fragt,|du|den Weg|kennst|kennen
Wir möchten wissen,|der Kurs|ausfallen|muss|müssen
Er fragt nach,|die Anmeldung|angekommen|ist|sein
Ich weiß nicht,|wir|hier parken|dürfen|dürfen
Sie prüft,|das Angebot|noch|gilt|gelten
Wir fragen uns,|es|morgen|regnet|regnen
Er möchte wissen,|sie|ihm helfen|kann|können
""")

gaps(37, 'wann|wo|warum|wie|wer|was|wohin|woher', """
Ich weiß nicht, ___ der Kurs beginnt. (Uhrzeit)|wann
Kannst du sagen, ___ die Apotheke ist? (Ort)|wo
Er fragt, ___ der Zug ausfällt. (Grund)|warum
Sie erklärt, ___ das Gerät funktioniert. (Art und Weise)|wie
Wir wissen nicht, ___ angerufen hat. (Person)|wer
Ich frage, ___ du bestellen möchtest. (Sache)|was
Er möchte wissen, ___ du fährst. (Ziel)|wohin
Sag mir, ___ dieses Paket kommt. (Herkunft)|woher
Ich frage, ___ die Prüfung stattfindet. (Datum)|wann
Sie weiß, ___ der Schlüssel liegt. (Ort)|wo
""", "The requested information determines the W-word '{answer}'; in an indirect question the finite verb stays at the end.")

for connector,context in [
 ('wann','Ich weiß nicht,|der Kurs|morgen|beginnt|beginnen'),
 ('wo','Sie fragt,|die Apotheke|genau|liegt|liegen'),
 ('warum','Wir verstehen nicht,|der Zug|heute|ausfällt|ausfallen'),
 ('wie','Er erklärt,|das Gerät|genau|funktioniert|funktionieren'),
 ('wer','Ich möchte wissen,|uns|heute|hilft|helfen'),
 ('was','Sie fragt,|du|morgen kaufen|möchtest|möchten'),
 ('wohin','Wir wissen nicht,|er|heute|fährt|fahren'),
 ('woher','Er fragt,|der Lärm|eigentlich|kommt|kommen'),
 ('wann','Sag mir,|die Prüfung|morgen|endet|enden'),
 ('wie','Ich frage,|man|die Datei speichern|kann|können'),
]:
    clauses(37,connector,context)

for adverb in ['deshalb','deswegen','daher','darum']:
    for cause, subject, verb, rest in [
        ('Der Zug fällt aus.', 'wir', 'nehmen', 'den Bus'),
        ('Es regnet.', 'ich', 'bleibe', 'zu Hause'),
        ('Die Miete ist hoch.', 'sie', 'sucht', 'eine andere Wohnung'),
        ('Er ist krank.', 'er', 'geht', 'zum Arzt'),
        ('Wir haben wenig Zeit.', 'wir', 'fahren', 'sofort los')]:
        correct = f'{verb} {subject} {rest}'
        LESSONS.setdefault(38, []).append(question(f'{cause} {adverb.capitalize()} ___.', correct,
            [f'{subject} {verb} {rest}',f'{subject} {rest} {verb}',f'{verb} {rest} {subject}'],
            f"{adverb.capitalize()} occupies the first position in a main clause, so '{verb}' must follow immediately.", 'Choose the neutral main-clause order.'))

gaps(39, 'auf|über|für|an|um|bei|mit|von', """
Ich interessiere mich ___ den Kurs.|für
Sie freut sich ___ den Urlaub nächste Woche. (Vorfreude)|auf
Wir freuen uns ___ das Geschenk, das schon hier liegt.|über
Er erinnert sich ___ die Reise.|an
Ich kümmere mich ___ die Kinder.|um
Sie beschwert sich ___ den Lärm. (Thema)|über
Wir bedanken uns ___ die Hilfe. (Grund)|für
Er entschuldigt sich ___ der Kollegin. (Person)|bei
Ich bereite mich ___ die Prüfung vor.|auf
Sie bewirbt sich ___ eine Stelle.|um
Wir unterhalten uns ___ den Film. (Thema)|über
Er beschäftigt sich ___ Grammatik.|mit
Ich verabschiede mich ___ meinen Gästen.|von
Sie gewöhnt sich ___ den neuen Alltag.|an
Wir ärgern uns ___ die Verspätung.|über
Er erkundigt sich ___ der Mitarbeiterin. (Ansprechperson)|bei
Ich treffe mich ___ einem Freund.|mit
Sie entscheidet sich ___ das günstigere Angebot.|für
Wir verlassen uns ___ deine Zusage.|auf
Er bemüht sich ___ eine Lösung.|um
""", "This reflexive verb is learned with the fixed preposition '{answer}'; retain the whole verb-preposition frame.")

gaps(40, 'jemand|jemanden|jemandem|niemand|niemanden|niemandem|etwas|nichts', """
___ hat geklingelt; ich habe eine Person gesehen.|Jemand|Jemand refers to an unspecified person as subject; it is capitalized initially.
Ich sehe ___ im Flur. (eine unbekannte Person; mit Kasusendung)|jemanden
Sie hilft ___. (einer unbekannten Person; mit Kasusendung)|jemandem
Hier ist ___; das Zimmer ist leer.|niemand
Ich kenne hier ___. (keine Person; mit Kasusendung)|niemanden
Er vertraut ___. (keiner Person; mit Kasusendung)|niemandem
Hat ___ meinen Schlüssel gesehen? (eine Person)|jemand
Wir suchen ___. (eine Person; mit Kasusendung)|jemanden
Ich spreche mit ___. (einer Person; mit Kasusendung)|jemandem
___ war zu Hause; alle waren weg.|Niemand|Niemand is the subject meaning no person; capitalize it initially.
Die Polizei hat ___ gefunden. (keine Person; mit Kasusendung)|niemanden
Sie hat ___ davon erzählt. (keiner Person; mit Kasusendung)|niemandem
Ich möchte ___ trinken. (eine Sache)|etwas
In der leeren Schachtel ist ___. (keine Sache)|nichts
___ wartet vor der Tür. (eine Person)|Jemand|Jemand is the nominative subject, capitalized at the start.
Wir brauchen ___ für die Arbeit. (eine Person; mit Kasusendung)|jemanden
Der Mantel gehört ___. (einer unbekannten Person; mit Kasusendung)|jemandem
___ muss mehr bezahlen; alles ist kostenlos.|Niemand|Niemand is a subject referring to no person.
Ich habe ___ angerufen. (keine Person; mit Kasusendung)|niemanden
Ich bin mit ___ verabredet. (keiner Person; mit Kasusendung)|niemandem
""", {'jemand':'Jemand is nominative and refers to a person.', 'jemanden':'The explicitly inflected accusative form is jemanden; the verb requires an object in accusative.', 'jemandem':'The explicitly inflected dative form is jemandem.', 'niemand':'Niemand is the nominative subject meaning no one.', 'niemanden':'The explicitly inflected accusative negative person pronoun is niemanden.', 'niemandem':'The explicitly inflected dative negative person pronoun is niemandem.', 'etwas':'Etwas refers to an unspecified thing, rather than a person.', 'nichts':'Nichts means no thing, unlike niemand for no person.'})

gaps(41, 'welcher|welche|welches|welchen|welchem', """
Hier sind zwei Mäntel. ___ gefällt dir? (Frage)|Welcher|'der Mantel' is masculine singular. The standalone form of welcher replaces it here, so the nominative form is 'Welcher'.
Du brauchst Stifte? Ich habe ___. (unbestimmte Menge)|welche|'die Stifte' is plural. The standalone form of welcher replaces it here, so the accusative form is 'welche'.
Von den Kleidern: ___ nimmst du? (Akkusativ Singular)|Welches|'das Kleid' is neuter singular. The standalone form of welcher replaces it here, so the accusative form is 'Welches'.
Es gibt mehrere Busse. Mit ___ fahren wir? (Singular)|welchem|'der Bus' is masculine singular. The standalone form of welcher replaces it here, so the dative form is 'welchem'.
Von den Taschen: ___ gehört dir?|Welche|'die Tasche' is feminine singular. The standalone form of welcher replaces it here, so the nominative form is 'Welche'.
Ich brauche Klebstoff. Hast du ___? (unbestimmte Menge)|welchen|'der Klebstoff' is masculine singular. The standalone form of welcher replaces it here, so the accusative form is 'welchen'.
Wir brauchen Milch. Hast du ___? (unbestimmte Menge)|welche|'die Milch' is feminine singular. The standalone form of welcher replaces it here, so the accusative form is 'welche'.
Es gibt mehrere Geräte. ___ funktioniert? (Singular)|Welches|'das Gerät' is neuter singular. The standalone form of welcher replaces it here, so the nominative form is 'Welches'.
Die Schuhe sind schön. ___ kaufst du? (Plural)|Welche|'die Schuhe' is plural. The standalone form of welcher replaces it here, so the accusative form is 'Welche'.
Ich brauche einen Stift. Mit ___ schreibst du? (Singular)|welchem|'der Stift' is masculine singular. The standalone form of welcher replaces it here, so the dative form is 'welchem'.
Wir suchen Bücher. Hier liegen ___. (einige)|welche|'die Bücher' is plural. The standalone form of welcher replaces it here, so the nominative form is 'welche'.
Hier sind zwei Frauen. Mit ___ hast du gesprochen? (Singular)|welcher|'die Frau' is feminine singular. The standalone form of welcher replaces it here, so the dative form is 'welcher'.
Es gibt mehrere Züge. ___ fährt zuerst?|Welcher|'der Zug' is masculine singular. The standalone form of welcher replaces it here, so the nominative form is 'Welcher'.
Ich suche frisches Brot. Hast du ___? (unbestimmte Menge)|welches|'das Brot' is neuter singular. The standalone form of welcher replaces it here, so the accusative form is 'welches'.
Diese Äpfel sind reif. Ich nehme ___. (einige)|welche|'die Äpfel' is plural. The standalone form of welcher replaces it here, so the accusative form is 'welche'.
Hier stehen zwei Wagen. ___ leihst du mir? (Singular)|Welchen|'der Wagen' is masculine singular. The standalone form of welcher replaces it here, so the accusative form is 'Welchen'.
Das sind die Farben. Mit ___ malst du? (Plural)|welchen|'die Farben' is plural. The standalone form of welcher replaces it here, so the dative form is 'welchen'.
Es gibt zwei Schulen. ___ besuchst du?|Welche|'die Schule' is feminine singular. The standalone form of welcher replaces it here, so the accusative form is 'Welche'.
Ich habe Papier. Brauchst du ___? (unbestimmte Menge)|welches|'das Papier' is neuter singular. The standalone form of welcher replaces it here, so the accusative form is 'welches'.
Die Schlüssel liegen dort. ___ ist deiner?|Welcher|'der Schlüssel' is masculine singular. The standalone form of welcher replaces it here, so the nominative form is 'Welcher'.
""")

gaps(42, 'hätte|hätten|wäre|wären|könnte|könnten|könntest|hättest', """
Ich ___ gern einen Termin. (haben, höflich)|hätte
___ Sie bitte das Fenster öffnen? (können, höflich)|Könnten|Formal Sie takes könnten; initial capitalization is required.
Es ___ nett, wenn Sie kurz warteten. (sein)|wäre
Wir ___ gern zwei Einzelzimmer. (haben)|hätten
___ du mir bitte helfen? (können)|Könntest|The polite du form is könntest.
Ich ___ Ihnen morgen Bescheid geben. (können)|könnte
___ Sie mit einem späteren Termin zufrieden? (sein)|Wären|Formal Sie uses wären in this tentative question.
___ du kurz Zeit für mich? (haben, höflich)|Hättest|Hättest is the tentative du form of haben.
Wir ___ Ihnen einen anderen Tag anbieten. (können)|könnten
Ein ruhiges Zimmer ___ mir lieber. (sein)|wäre
Ich ___ noch eine Frage. (haben, höflich)|hätte
___ Sie etwas Geduld? (haben, höflich)|Hätten|Formal Sie takes hätten for a polite request.
Das ___ eine gute Lösung. (sein, vorsichtig)|wäre
___ du die Rechnung prüfen? (können, höflich)|Könntest|Könntest is Konjunktiv II for a polite informal request.
Wir ___ gern einen Tisch am Fenster. (haben)|hätten
Ich ___ morgen vorbeikommen. (können, vorsichtig)|könnte
___ Sie so freundlich, mich anzurufen? (sein)|Wären|Wären Sie so freundlich is a polite formal request frame.
___ du lieber einen anderen Termin? (haben)|Hättest|The tentative du form is hättest.
___ Sie bitte etwas langsamer sprechen? (können)|Könnten|Könnten Sie expresses polite possibility as a request.
Ich ___ Ihnen sehr dankbar. (sein)|wäre
""", "The requested Konjunktiv II form '{answer}' makes the preference or request tentative and agrees with the subject.")

fraction_labels = {
 'half':('One of two equal parts', 'Hälfte or ein Halb denotes one half, 1/2, rather than a rank.'),
 'third':('One of three equal parts', 'Ein Drittel is 1/3 of the whole.'),
 'quarter':('One of four equal parts', 'Ein Viertel is 1/4 of a quantity; no clock time is meant here.'),
 'threequarters':('Three of four equal parts', 'Drei Viertel denotes 3/4 of the stated whole.'),
 'rank':('A position in a sequence', 'An ordinal such as dritte identifies rank, not a fraction.'),
}
meanings(43, """
Die Hälfte des Kuchens ist übrig.|half
Ein Drittel der Gruppe fehlt.|third
Ein Viertel des Preises ist bezahlt.|quarter
Drei Viertel der Plätze sind besetzt.|threequarters
Das ist der dritte Vorschlag.|rank
Wir teilen die Hälfte des Brotes.|half
Ein Drittel der Strecke ist geschafft.|third
Ein Viertel der Einwohner wohnt hier.|quarter
Drei Viertel des Tages sind vorbei.|threequarters
Sie wohnt im vierten Stock.|rank
Die Hälfte der Miete zahlt er.|half
Ein Drittel des Gartens gehört ihr.|third
Ein Viertel der Menge reicht.|quarter
Drei Viertel der Antworten sind richtig.|threequarters
Er ist der zweite Bewerber.|rank
Ein halbes Kilo Äpfel reicht.|half
Ein Drittel des Geldes bleibt übrig.|third
Ein Viertel Liter Milch fehlt.|quarter
Drei Viertel des Weges liegen hinter uns.|threequarters
Der erste Abschnitt ist kurz.|rank
""", fraction_labels, 'Which quantity or sequence relation is expressed?')

gaps(44, 'montags|dienstags|mittwochs|donnerstags|freitags|samstags|sonntags|morgens|abends|täglich|werktags', """
Jeden Montag lerne ich. Ich lerne ___.|montags
Jeden Dienstag arbeite ich. Ich arbeite ___.|dienstags
Jeden Mittwoch laufe ich. Ich laufe ___.|mittwochs
Jeden Donnerstag koche ich. Ich koche ___.|donnerstags
Jeden Freitag telefoniere ich. Ich telefoniere ___.|freitags
Jeden Samstag kaufe ich ein. Ich kaufe ___ ein.|samstags
Jeden Sonntag schlafe ich lange. Ich schlafe ___ lange.|sonntags
Jeden Morgen trinke ich Tee. Ich trinke ___ Tee.|morgens
Jeden Abend lese ich. Ich lese ___.|abends
Jeden Tag übe ich. Ich übe ___.|täglich
An Werktagen ist geöffnet. Es ist ___ geöffnet.|werktags
Der Kurs ist jeden Montag. Der Kurs ist ___.|montags
Wir treffen uns jeden Dienstag. Wir treffen uns ___.|dienstags
Sie kommt jeden Mittwoch. Sie kommt ___.|mittwochs
Er arbeitet jeden Donnerstag. Er arbeitet ___.|donnerstags
Wir fahren jeden Freitag. Wir fahren ___.|freitags
Der Markt ist jeden Samstag. Der Markt ist ___.|samstags
Das Museum ist jeden Sonntag offen. Es ist ___ offen.|sonntags
Sie läuft jeden Morgen. Sie läuft ___.|morgens
Wir üben jeden Tag. Wir üben ___.|täglich
""", "The recurring-time adverb '{answer}' expresses the repeated schedule stated in the first sentence and is written lowercase inside the sentence.")

counts = [(1,'einmal'),(2,'zweimal'),(3,'dreimal'),(4,'viermal'),(5,'fünfmal'),(6,'sechsmal'),(7,'siebenmal'),(8,'achtmal'),(9,'neunmal'),(10,'zehnmal')]
for n, word in counts:
    alternatives = [w for m,w in counts if m != n][:3]
    for prompt in [f'Ich habe genau {n} {"Versuch" if n==1 else "Versuche"} gemacht. Ich habe es ___ versucht.', f'Sie übt {n} Mal pro Woche. Sie übt ___ pro Woche.']:
        LESSONS.setdefault(45, []).append(question(prompt, word, alternatives,
            f"{word.capitalize()} counts {n} occurrence(s); pro Woche makes the second pattern a weekly frequency.", 'Choose the matching repetition count.'))

factors = [(1,'einfach'),(2,'zweifach'),(3,'dreifach'),(4,'vierfach'),(5,'fünffach'),(6,'sechsfach'),(7,'siebenfach'),(8,'achtfach'),(9,'neunfach'),(10,'zehnfach')]
for n, word in factors:
    alternatives = [w for m,w in factors if m != n][:3]
    for base in [2,5]:
        LESSONS.setdefault(46, []).append(question(f'Früher waren es {base} Liter, jetzt {base*n} Liter. Die Menge ist ___ so groß. (Faktor {n})',word, alternatives,
            f"{base*n} divided by {base} is {n}; '{word}' denotes this multiplicative factor, not how often an event happens.", 'Choose the multiplicative form.'))

enumeration = ['erstens','zweitens','drittens','viertens','fünftens','sechstens','siebtens','achtens','neuntens','zehntens']
for i, word in enumerate(enumeration,1):
    for noun in ['Grund','Schritt']:
        LESSONS.setdefault(47, []).append(question(f'Als Aufzählungsadverb für {noun} Nummer {i}: ___',word,
            [w for w in enumeration if w != word][:3],
            f"'{word}' introduces item {i} in a list; it is an adverb and receives no adjective ending.", 'Choose the enumeration adverb.'))

ordinals = [(3,'dritt'),(4,'viert'),(5,'fünft'),(6,'sechst'),(7,'siebt'),(8,'acht'),(9,'neunt'),(10,'zehnt'),(20,'zwanzigst'),(21,'einundzwanzigst')]
for n, stem in ordinals:
    for prompt, ending, why in [
        (f'Der ___ Vorschlag ist gut. (Nummer {n})','e','After der in nominative singular, the ordinal takes -e.'),
        (f'Mit dem ___ Vorschlag bin ich zufrieden. (Nummer {n})','en','After dem in dative, the ordinal takes -en.')]:
        LESSONS.setdefault(48, []).append(question(prompt, stem+ending,[stem+e for e in ['e','en','er','es','em'] if e!=ending][:3],why,'Complete the ordinal adjective.'))

gaps(49, 'des|der|dem|den|die|das', """
Das ist das Dach ___ Hauses.|des|The blank introduces a genitive phrase expressing possession or a relationship. 'das Haus' is neuter singular, so its definite article is 'des'. The noun also takes '-s' or '-es'.
Die Tasche ___ Frau ist rot.|der|The blank introduces a genitive phrase expressing possession or a relationship. 'die Frau' is feminine singular, so its definite article is 'der'.
Die Namen ___ Kinder stehen hier. (Plural)|der|The blank introduces a genitive phrase expressing possession or a relationship. 'die Kinder' is plural, so its definite article is 'der'.
Die Tür ___ Büros ist zu.|des|The blank introduces a genitive phrase expressing possession or a relationship. 'das Büro' is neuter singular, so its definite article is 'des'. The noun also takes '-s' or '-es'.
Der Titel ___ Buches ist lang.|des|The blank introduces a genitive phrase expressing possession or a relationship. 'das Buch' is neuter singular, so its definite article is 'des'. The noun also takes '-s' or '-es'.
Das Ende ___ Reise war schön.|der|The blank introduces a genitive phrase expressing possession or a relationship. 'die Reise' is feminine singular, so its definite article is 'der'.
Die Arbeit ___ Kollegen ist fertig. (Plural)|der|The blank introduces a genitive phrase expressing possession or a relationship. 'die Kollegen' is plural, so its definite article is 'der'.
Die Öffnungszeiten ___ Geschäfts haben sich geändert.|des|The blank introduces a genitive phrase expressing possession or a relationship. 'das Geschäft' is neuter singular, so its definite article is 'des'. The noun also takes '-s' or '-es'.
Der Anfang ___ Films ist spannend.|des|The blank introduces a genitive phrase expressing possession or a relationship. 'der Film' is masculine singular, so its definite article is 'des'. The noun also takes '-s' or '-es'.
Die Nummer ___ Wohnung fehlt.|der|The blank introduces a genitive phrase expressing possession or a relationship. 'die Wohnung' is feminine singular, so its definite article is 'der'.
Die Farbe ___ Autos gefällt mir.|des|The blank introduces a genitive phrase expressing possession or a relationship. 'das Auto' is neuter singular, so its definite article is 'des'. The noun also takes '-s' or '-es'.
Die Stimme ___ Lehrerin ist leise.|der|The blank introduces a genitive phrase expressing possession or a relationship. 'die Lehrerin' is feminine singular, so its definite article is 'der'.
Die Rechte ___ Arbeitnehmer sind wichtig. (Plural)|der|The blank introduces a genitive phrase expressing possession or a relationship. 'die Arbeitnehmer' is plural, so its definite article is 'der'.
Der Preis ___ Fahrrads ist hoch.|des|The blank introduces a genitive phrase expressing possession or a relationship. 'das Fahrrad' is neuter singular, so its definite article is 'des'. The noun also takes '-s' or '-es'.
Die Dauer ___ Ausbildung beträgt drei Jahre.|der|The blank introduces a genitive phrase expressing possession or a relationship. 'die Ausbildung' is feminine singular, so its definite article is 'der'.
Der Garten ___ Nachbarn ist groß.|des|The blank introduces a genitive phrase expressing possession or a relationship. 'der Nachbar' is masculine singular, so its definite article is 'des'. As a weak masculine noun, 'Nachbar' takes '-n' in this phrase.
Die Meinung ___ Eltern ist klar.|der|The blank introduces a genitive phrase expressing possession or a relationship. 'die Eltern' is plural, so its definite article is 'der'.
Die Adresse ___ Hotels steht hier.|des|The blank introduces a genitive phrase expressing possession or a relationship. 'das Hotel' is neuter singular, so its definite article is 'des'. The noun also takes '-s' or '-es'.
Der Inhalt ___ Tasche ist nass.|der|The blank introduces a genitive phrase expressing possession or a relationship. 'die Tasche' is feminine singular, so its definite article is 'der'.
Die Ergebnisse ___ Prüfungen kommen morgen. (Plural)|der|The blank introduces a genitive phrase expressing possession or a relationship. 'die Prüfungen' is plural, so its definite article is 'der'.
""")

gaps(50, 'des|der|dem|den|die|das|einer|einem|einen', """
Innerhalb ___ Woche bekommen Sie Bescheid. (unbestimmter Artikel)|einer|In formal written German, 'innerhalb' takes the genitive here. 'die Woche' is feminine singular, so the indefinite article is 'einer'.
Außerhalb ___ Stadt ist es ruhiger. (bestimmter Artikel)|der|In formal written German, 'außerhalb' takes the genitive here. 'die Stadt' is feminine singular, so the definite article is 'der'.
Statt ___ Originals schicken wir eine Kopie. (bestimmter Artikel)|des|In formal written German, 'statt' takes the genitive here. 'das Original' is neuter singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Anstatt ___ Autos nehmen wir das Rad. (bestimmter Artikel)|des|In formal written German, 'anstatt' takes the genitive here. 'das Auto' is neuter singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Innerhalb ___ Gebäudes gilt Rauchverbot. (bestimmter Artikel)|des|In formal written German, 'innerhalb' takes the genitive here. 'das Gebäude' is neuter singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Außerhalb ___ Öffnungszeiten ist geschlossen. (Plural)|der|In formal written German, 'außerhalb' takes the genitive here. 'die Öffnungszeiten' is plural, so the definite article is 'der'.
Statt ___ Rechnung bekam ich eine Mahnung. (bestimmter Artikel)|der|In formal written German, 'statt' takes the genitive here. 'die Rechnung' is feminine singular, so the definite article is 'der'.
Innerhalb ___ Monats muss es fertig sein. (bestimmter Artikel)|des|In formal written German, 'innerhalb' takes the genitive here. 'der Monat' is masculine singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Außerhalb ___ Geländes darf man parken. (bestimmter Artikel)|des|In formal written German, 'außerhalb' takes the genitive here. 'das Gelände' is neuter singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Anstatt ___ Lehrerin kommt der Leiter. (bestimmter Artikel)|der|In formal written German, 'anstatt' takes the genitive here. 'die Lehrerin' is feminine singular, so the definite article is 'der'.
Innerhalb ___ Grenzen gilt das Gesetz. (Plural)|der|In formal written German, 'innerhalb' takes the genitive here. 'die Grenzen' is plural, so the definite article is 'der'.
Außerhalb ___ Arbeitszeit bin ich nicht erreichbar. (bestimmter Artikel)|der|In formal written German, 'außerhalb' takes the genitive here. 'die Arbeitszeit' is feminine singular, so the definite article is 'der'.
Statt ___ Briefes schreibe ich eine E-Mail. (bestimmter Artikel)|des|In formal written German, 'statt' takes the genitive here. 'der Brief' is masculine singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Innerhalb ___ Frist zahlen wir. (bestimmter Artikel)|der|In formal written German, 'innerhalb' takes the genitive here. 'die Frist' is feminine singular, so the definite article is 'der'.
Außerhalb ___ Dorfes liegt ein See.|des|In formal written German, 'außerhalb' takes the genitive here. 'das Dorf' is neuter singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Anstatt ___ Vertrags bekam sie ein Angebot. (bestimmter Artikel)|des|In formal written German, 'anstatt' takes the genitive here. 'der Vertrag' is masculine singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Innerhalb ___ Jahres änderte sich alles. (bestimmter Artikel)|des|In formal written German, 'innerhalb' takes the genitive here. 'das Jahr' is neuter singular, so the definite article is 'des'. The noun also takes a genitive '-s' or '-es'.
Außerhalb ___ Schule wartet die Gruppe.|der|In formal written German, 'außerhalb' takes the genitive here. 'die Schule' is feminine singular, so the definite article is 'der'.
Statt ___ Geschenke sammeln wir Geld. (Plural)|der|In formal written German, 'statt' takes the genitive here. 'die Geschenke' is plural, so the definite article is 'der'.
Innerhalb ___ Stunde ist er da. (unbestimmter Artikel)|einer|In formal written German, 'innerhalb' takes the genitive here. 'die Stunde' is feminine singular, so the indefinite article is 'einer'.
""")
