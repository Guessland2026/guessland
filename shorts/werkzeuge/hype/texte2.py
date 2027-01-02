"""Drehbuecher 9 bis 16 -> texte.json. *Wort* = gelb hervorgehoben im Untertitel"""
import json
def N(s,w=0,**k): return ['N',s,{'w':w,**k}]
def S(i,p,*z): return {'id':i,'p':p,'z':[list(q) for q in z],'nach':.08,'vor':.08}
R=['R',"It's low tide."];R2=['R','Much better.'];B=['B','Do we match?'];B2=['B','Looks fine to me.'];K=['K','We are gaining on them.'];K2=['K','Hole in one.',{'laut':'hˈəʊl ɪn wˈʌn.'}];W=['W',"He's just hungry."];W2=['W','It floats.']
T=json.load(open('texte.json'))
T['9']=[S('hook',12,N("You're so cooked, that you went for a swim. In the *Sahara.*"),R),
 S('tuch',37,N("You reserved a spot. With a *towel.* There are nine million square kilometers.")),
 S('kamel',76,N("You found the lifeguard. That is a *camel.* He can't swim either.")),
 S('graben',118,N("So you dig for the sea. You found more *sand.*",1)),
 S('fata',187,N("Wait. Water! No. It's a *mirage!* It was never there!",3),R),
 S('gans',255,N("Why is there a goose? Why does he sell *ice cream?*",2)),
 S('ende',999,N("He has a *pool?*",2),N("The sign says, no sand. You are only sand. All because",1))]
T['10']=[S('hook',12,N("You're so cooked, that you're Italy. And you're on a date with a *boot.*"),B),
 S('gummi',35,N("You have always looked for the other boot. This one is from a *garage sale.*")),
 S('nz',73,N("Then you meet New Zealand. Also a boot. But *upside down.*"),B),
 S('lou',119,N("And then. Louisiana. An actual *boot.* You bring flowers.")),
 S('tanz',176,N("Left boot. Right boot. It's a match! I'm not *crying.*",1)),
 S('gans',262,N("Wait. Who is *wearing* you? Why is the goose wearing you?",3)),
 S('ende',999,N("He's going for a walk. In Italy. *And* Louisiana. All because",1))]
T['11']=[S('hook',12,N("You're so cooked, that you rode into battle. On a *carousel.*"),K),
 S('feind',38,N("The enemy is right in front of you. He is on a *pig.* With cotton candy.")),
 S('rohr',79,N("You send for more horses. They are also *plastic.*")),
 S('runde',131,N("You have been chasing him for two hours. You passed the ticket booth *four hundred* times.",1)),
 S('kreis',196,N("Sir! It's a circle! He is also *behind* you!",3),K),
 S('gans',263,N("And why is there a goose? Why is there a *turbo* button?",2)),
 S('ende',999,N("No. Goose. *Don't!*",3),N("This is not a war. This is a blender. All because",1))]
T['12']=[S('hook',12,N("You're so cooked, that you adopted a *black hole.* His name is Kevin."),W),
 S('socke',39,N("He ate a sock. Then the other sock. Then the *washing machine.*")),
 S('arzt',81,N("You took him to the vet. There is no *vet* anymore.",1)),
 S('zeit',127,N("He ate *Tuesday.* It just goes Monday, Wednesday now.",1),W),
 S('text',204,N("Kevin, no! Not the *subtitles!* I need those!",3)),
 S('gans',266,N("Why is there a goose? Goose. Do not *pet* him.",2)),
 S('ende',999,N("He put him in the *briefcase.*",2),N("What else is in there? And all because",1))]
T['13']=[S('hook',12,N("You're so cooked, that you *fixed* the Leaning Tower of Pisa."),R2),
 S('fotos',38,N("Now all the tourists look *insane.*")),
 S('banane',75,N("You didn't stop there. You straightened a *banana.* You straightened a *camel.*")),
 S('bogen',124,N("You straightened a rainbow. It's just a *stripe* now.",1),R2),
 S('erde',203,N("Not the *Earth!* It's supposed to lean! That's why we have summer!",3)),
 S('gans',261,N("Why is there a goose? Goose. Do not *lean* on that.",2)),
 S('ende',999,N("It's leaning again. He sells *tickets* now. All because",1))]
T['14']=[S('hook',12,N("You're so cooked, that you hung the world *upside down.*"),B2),
 S('pingu',37,N("The penguins are on top now. They are being *rude* about it.")),
 S('baer',74,N("The polar bear is holding on. With *one* paw.",1)),
 S('meer',126,N("And the ocean is leaking. Into the *gift shop.*",1),B2),
 S('kopf',208,N("Turn it around! Not *yourself!* The map!",3)),
 S('all',249,N("Hold on. Space has no *up.* The map was fine.",1)),
 S('ende',999,N("Then why is the goose hanging it *sideways?*",2),N("It's art now. He sold it for nine million. All because",1))]
T['15']=[S('hook',12,N("You're so cooked, that you brought a *cannon.* To mini golf."),K2),
 S('muehle',39,N("That is a windmill. It's hole three. You gave it a final *warning.*")),
 S('schuss',88,N("You fire. The ball is in *Belgium* now. We don't talk about Belgium.",1)),
 S('zettel',141,N("Par is three. You are on *eight hundred* and twelve.",1),K2),
 S('graben',206,N("Stop digging! It's plastic grass! That is a *birthday party!*",3)),
 S('gans',262,N("Why is there a goose? Why does he have a *tiny* club?",2)),
 S('ende',999,N("He just, *tapped* it in.",1),N("The trophy is bigger than you. All because",1))]
T['16']=[S('hook',12,N("You're so cooked, that you gave *Saturn* a bath."),W2),
 S('ring',36,N("Okay. That's true. Saturn is lighter than water. But it left a *ring.*")),
 S('jup',83,N("Then you put in Jupiter. Jupiter does *not* float.",1)),
 S('mars',129,N("You used Mars as a *bath bomb.*",1),W2),
 S('pluto',207,N("Where is Pluto? Don't pull the plug! Do *not* pull the plug!",3)),
 S('gans',263,N("Why is there a goose? Is he wearing the *rings?*",2)),
 S('ende',999,N("No. Not the *Sun.* Put the Sun down!",3),N("It is quite cozy, actually. All because",1))]
json.dump(T,open('texte.json','w'),ensure_ascii=False,indent=1)
