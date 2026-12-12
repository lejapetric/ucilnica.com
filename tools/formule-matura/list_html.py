r"""List s formulami na maturi, prepisan v HTML (formule v MathJax).

Prepis uradnega lista iz izpitnih pol Matematika, spomladanski rok 2026 (RIC):
osnovna raven (1 stran) in višja raven (2 strani). Vsak vnos ima ključ, enak ključem
v vstavi.py (MAT_OR / MAT_VR), da se vnosi, ki jih snov rabi, označijo z markerjem.

Zapis vnosa: $…$ je formula v besedilu, [[…]] formula v okvirčku (kot na uradnem listu).
"""
import re

V = {
    "kubi": ("Vsota in razlika kubov", r"""
Za poljubna $a,\ b \in \mathbb{R}$ velja [[a^3 \pm b^3 = (a \pm b)(a^2 \mp ab + b^2)]]."""),
    "potence": ("Vsota in razlika potenc z naravnim eksponentom", r"""
Za poljubna $a,\ b \in \mathbb{R}$ in za poljubno naravno število $n$ velja
[[a^{2n+1} + b^{2n+1} = (a + b)(a^{2n} - a^{2n-1}b + a^{2n-2}b^2 - \ldots + a^2b^{2n-2} - ab^{2n-1} + b^{2n})]],
[[a^n - b^n = (a - b)(a^{n-1} + a^{n-2}b + a^{n-3}b^2 + \ldots + a^2b^{n-3} + ab^{n-2} + b^{n-1})]]."""),
    "evklid": ("Evklidov in višinski izrek", r"""
Pravokotni trikotnik ima kateti $a$ in $b$ ter hipotenuzo $c$. Višina na hipotenuzo je $v_c$,
pravokotna projekcija katete $a$ na hipotenuzo je $a_1$, pravokotna projekcija katete $b$ na
hipotenuzo pa $b_1$. Tedaj velja [[a^2 = ca_1,\ b^2 = cb_1]], [[v_c^2 = a_1 b_1]]."""),
    "polmera": ("Polmera trikotniku včrtanega in očrtanega kroga", r"""
Trikotnik ima stranice $a,\ b$ in $c$, polovica obsega je $s = \frac{a + b + c}{2}$, ploščina je
$S$, polmer danemu trikotniku včrtanega kroga je $r$ in polmer danemu trikotniku očrtanega kroga
je $R$. Tedaj je [[r = \frac{S}{s}]] in [[R = \frac{abc}{4S}]]."""),
    "heron": ("Heronova formula", r"""
Trikotnik ima stranice $a,\ b$ in $c$, polovica obsega je $s = \frac{a + b + c}{2}$. Tedaj je
njegova ploščina [[S = \sqrt{s(s - a)(s - b)(s - c)}]]."""),
    "ploscina": ("Ploščina trikotnika", r"""
Naj bodo $A(x_1,\ y_1),\ B(x_2,\ y_2)$ in $C(x_3,\ y_3)$ točke v ravnini. Ploščina trikotnika z
oglišči $A,\ B$ in $C$ je
[[S = \frac{1}{2}\left|(x_2 - x_1)(y_3 - y_1) - (x_3 - x_1)(y_2 - y_1)\right|]]."""),
    "krogla": ("Krogla", r"""
Površina in prostornina krogle s polmerom $r$ sta [[P = 4\pi r^2,\ V = \frac{4\pi r^3}{3}]]."""),
    "razdalja": ("Razdalja točke od premice", r"""
Naj bodo $a,\ b,\ c,\ x_0,\ y_0 \in \mathbb{R}$ in naj $a$ in $b$ ne bosta oba enaka 0.
Razdalja točke $T_0(x_0,\ y_0)$ od premice $p$ z enačbo $ax + by + c = 0$ je
[[d(T_0,\ p) = \frac{|ax_0 + by_0 + c|}{\sqrt{a^2 + b^2}}]]."""),
    "logaritem": ("Logaritem", r"""
Naj bosta $a > 0,\ a \ne 1,\ b > 0,\ b \ne 1$. Tedaj za vsak $x > 0$ velja
[[\log_a x = \frac{\log_b x}{\log_b a}]]."""),
    "adicijski": ("Adicijski izreki", r"""
Za poljubna $x,\ y \in \mathbb{R}$ velja [[\sin(x \pm y) = \sin x \cos y \pm \cos x \sin y]],
[[\cos(x \pm y) = \cos x \cos y \mp \sin x \sin y]]. Za poljubna
$x,\ y \in \mathbb{R} \setminus \left\{\frac{\pi}{2} + k\pi;\ k \in \mathbb{Z}\right\}$, za katera
je $x + y \ne \frac{\pi}{2} + k\pi$ za poljuben $k \in \mathbb{Z}$ in $\tan x \tan y \ne -1$, velja
[[\tan(x \pm y) = \frac{\tan x \pm \tan y}{1 \mp \tan x \tan y}]]."""),
    "polovicni": ("Kotne funkcije polovičnih kotov", r"""
Za poljuben $x \in \mathbb{R}$ velja [[\sin^2 \frac{x}{2} = \frac{1 - \cos x}{2}]],
[[\cos^2 \frac{x}{2} = \frac{1 + \cos x}{2}]]. Za poljuben
$x \in \mathbb{R} \setminus \{\pi + 2k\pi;\ k \in \mathbb{Z}\}$ velja
[[\tan \frac{x}{2} = \frac{\sin x}{1 + \cos x}]]."""),
    "faktorizacija": ("Faktorizacija vsote in razlike kotnih funkcij", r"""
Za poljubna $x,\ y \in \mathbb{R}$ velja
[[\sin x \pm \sin y = 2 \sin \frac{x \pm y}{2} \cos \frac{x \mp y}{2}]],
[[\cos x + \cos y = 2 \cos \frac{x + y}{2} \cos \frac{x - y}{2}]],
[[\cos x - \cos y = -2 \sin \frac{x + y}{2} \sin \frac{x - y}{2}]]."""),
    "razclenitev": ("Razčlenitev produkta kotnih funkcij", r"""
Za poljubna $x,\ y \in \mathbb{R}$ velja
[[\sin x \cdot \sin y = -\frac{1}{2}\bigl(\cos(x + y) - \cos(x - y)\bigr)]],
[[\cos x \cdot \cos y = \frac{1}{2}\bigl(\cos(x + y) + \cos(x - y)\bigr)]],
[[\sin x \cdot \cos y = \frac{1}{2}\bigl(\sin(x + y) + \sin(x - y)\bigr)]]."""),
    "elipsa": ("Elipsa", r"""
Elipsa v ravnini ima polosi $a$ in $b$ $(a > b)$, njena linearna ekscentričnost je $e$, njena
numerična ekscentričnost je $\varepsilon$. Tedaj velja [[e^2 = a^2 - b^2]],
[[\varepsilon = \frac{e}{a}]]."""),
    "hiperbola": ("Hiperbola", r"""
Hiperbola v ravnini ima realno polos $a$ in imaginarno polos $b$, njena linearna ekscentričnost
je $e$, njena numerična ekscentričnost je $\varepsilon$. Tedaj velja [[e^2 = a^2 + b^2]],
[[\varepsilon = \frac{e}{a}]]."""),
    "parabola": ("Parabola", r"""
Parabola v ravnini z enačbo $y^2 = 2px$ ima gorišče v [[G\left(\frac{p}{2},\ 0\right)]], enačba
premice vodnice dane parabole pa je [[x = -\frac{p}{2}]]."""),
    "aritm": ("Aritmetično zaporedje", r"""
Vsota prvih $n$ členov aritmetičnega zaporedja $(a_n)$ je [[S_n = \frac{n}{2}(a_1 + a_n)]]."""),
    "geom": ("Geometrijsko zaporedje", r"""
Vsota prvih $n$ členov geometrijskega zaporedja $(a_n)$ s kvocientom $q \in \mathbb{R}$ je
[[S_n = \frac{a_1(q^n - 1)}{q - 1}]], če je $q \ne 1$, in [[S_n = na_1]], če je $q = 1$."""),
    "limiti": ("Limiti", r"""
[[\lim_{n \to \infty}\left(1 + \frac{1}{n}\right)^n = \mathrm{e}]] in
[[\lim_{x \to 0} \frac{\sin x}{x} = 1]]."""),
    "nedolocen": ("Nedoločeni integral", r"""
Naj bo $a \in \mathbb{R} \setminus \{0\}$. Tedaj je za vsak $C \in \mathbb{R}$
[[\int \frac{\mathrm{d}x}{x^2 + a^2} = \frac{1}{a} \arctan \frac{x}{a} + C]] in
[[\int \frac{\mathrm{d}x}{\sqrt{1 - x^2}} = \arcsin x + C]]."""),
    "po_delih": ("Integracija po delih", r"""
Naj bo $D \subseteq \mathbb{R}$ in $u,\ v : D \to \mathbb{R}$ odvedljivi funkciji. Tedaj velja
[[\int u \, \mathrm{d}v = uv - \int v \, \mathrm{d}u]]."""),
    "volumen": ("Volumen rotacijskega telesa", r"""
Naj bo $f : [a,\ b] \to \mathbb{R}$ zvezna funkcija. Volumen telesa, ki ga dobimo tako, da lik, ki
ga omejujejo graf funkcije $f$, abscisna os ter premici $x = a$ in $x = b$, zavrtimo okrog abscisne
osi za $360^\circ$, je [[V = \pi \int_a^b \bigl(f(x)\bigr)^2 \, \mathrm{d}x]]."""),
    "bernoulli": ("Bernoullijeva formula", r"""
Naj bo $p$ verjetnost, da se v danem poskusu zgodi dogodek $A$. Verjetnost, da se dogodek $A$ v
$n$ zaporednih ponovitvah poskusa zgodi natanko $k$-krat, je
[[P(n,\ p,\ k) = \binom{n}{k} p^k (1 - p)^{n - k}]]."""),
    "odklon": ("Standardni odklon", r"""
Za podatke $x_1,\ x_2,\ \ldots,\ x_N$ in aritmetično sredino $\bar{x}$ velja
[[\sigma = \sqrt{\frac{(x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \cdots + (x_N - \bar{x})^2}{N}}]]."""),
}

# Strani lista po vrsti kot na uradnem listu: (ključ za označevanje, vnos)
OR = [[(k, k) for k in ["kubi", "evklid", "polmera", "heron", "ploscina", "krogla", "adicijski",
                        "polovicni", "elipsa", "hiperbola", "parabola", "aritm", "geom",
                        "limiti", "odklon"]]]
VR = [
    [("kubi", "potence")] + [(k, k) for k in ["evklid", "polmera", "heron", "ploscina", "krogla",
                                               "razdalja", "logaritem", "adicijski", "polovicni",
                                               "faktorizacija"]],
    [(k, k) for k in ["razclenitev", "elipsa", "hiperbola", "parabola", "aritm", "geom", "limiti",
                      "nedolocen", "po_delih", "volumen", "bernoulli", "odklon"]],
]


def _tex(t):
    # ulomki, integrali in limite v polni velikosti, kot na uradnem listu
    return ("\\displaystyle " + t) if re.search(r"\\(frac|int|lim|binom)", t) else t


def _besedilo(s):
    s = " ".join(s.split())
    # okvirček skupaj z ločilom za njim, da se pika ali vejica ne prelomi v novo vrstico
    s = re.sub(r"\[\[(.+?)\]\]([.,]?)",
               lambda x: f'<span class="lf-fz"><span class="lf-f">\\({_tex(x[1])}\\)</span>{x[2]}</span>', s)
    s = re.sub(r"\$(.+?)\$([.,]?)",
               lambda x: (f'<span class="lf-nw">\\({_tex(x[1])}\\){x[2]}</span>' if x[2]
                          else f"\\({_tex(x[1])}\\)"), s)
    return s.replace(" < ", " &lt; ").replace(" > ", " &gt; ")


def ima_formule(strani, kljuci):
    return any(k in kljuci for stran in strani for k, _ in stran)


def plosca(strani, kljuci, ime, razred):
    """Plošča z listom v HTML. Pokažejo se samo strani z označenimi vnosi (iz `kljuci`):
    obe drug ob drugi ali ena na sredini. Brez označenih vnosov le kratka opomba."""
    if not ima_formule(strani, kljuci):
        return (f'<div class="lf-plosca{razred}"><p class="lf-prazno">Na listu za {ime} za to snov '
                "ni formul, zato si jih moraš zapomniti.</p></div>")
    n = len(strani)
    papirji = []
    for i, stran in enumerate(strani):
        if not any(k in kljuci for k, _ in stran):
            continue
        vnosi = []
        for kljuc, vnos in stran:
            naslov, besedilo = V[vnos]
            oznacen = " lf-oznacen" if kljuc in kljuci else ""
            vnosi.append(f'<p class="lf-vnos{oznacen}"><strong>({naslov})</strong> '
                         f"{_besedilo(besedilo)}</p>")
        glava = '<h3 class="lf-naslov-lista">Formule</h3>' if i == 0 else ""
        napis = f'<p class="lf-st-strani">{i + 1}. stran od {n}</p>' if n > 1 else ""
        papirji.append(f'<div class="lf-papir lf-papir-html">{glava}{"".join(vnosi)}{napis}</div>')
    ena = " lf-ena" if len(papirji) == 1 else ""
    return (f'<div class="lf-plosca{razred}">'
            f'<div class="lf-html{ena}">{"".join(papirji)}</div></div>')
