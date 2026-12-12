#import "press.typ": *
#import "../newsreader-math.typ": newsreader-math
#set document(title:"Newsreader Math — The heat of a circle",author:"Math type lab")
#set page(width:470pt,height:638pt,margin:(x:37pt,top:36pt,bottom:40pt),fill:paper)
#set text(font:roman,size:12pt,fill:ink,lang:"en",fallback:false)
#set par(leading:.48em)
#show: newsreader-math
#let hpage(n,kind,title)={
  pagebreak()
  grid(columns:(auto,1fr,auto),column-gutter:12pt,align:horizon,
    tag[Newsreader Math], hair(),text(size:10pt,fill:ox,style:"italic",kind))
  v(14pt)
  text(size:31pt,title)
  place(bottom+left,dy:19pt,grid(columns:(1fr,auto),align:horizon,
    text(fill:muted,size:9pt,style:"italic")[An independent mathematical companion to Newsreader],
    text(size:10pt,fill:ox)[0#n]))
  v(1fr)
}
#let row(sz,body,tone:ink)={set text(size:sz,fill:tone);align(center,body);v(1fr)}
#let head(body)={tag(body);v(7pt)}
#let small(body)=text(size:10.5pt,fill:muted,body)
#let note(body)={small(body);v(1fr)}
#let waves(h:93pt,w:396pt) = {
  block(height:h,width:w)[
    #place(top+left,dy:h,line(length:w,stroke:.43pt+rule))
    #place(top+left,dx:w/2,line(end:(0pt,h),stroke:.43pt+rule))
    #for (j,t) in (.12,.33,1.15).enumerate() {
      let pts=range(301).map(i=>{
        let x=(i/150-1)*calc.pi
        let y=1+2*range(1,14).map(n=>calc.exp(-n*n*t)*calc.cos(n*x*1rad)).sum()
        (w*i/300,h*(1-y/5.15))
      })
      place(top+left, curve(stroke:(.84pt,1pt,1pt).at(j)+(ox,ink,rgb("78938c")).at(j),curve.move(pts.first()),..pts.slice(1).map(p=>curve.line(p))))
    }
  ]
}
// A cover built entirely out of the selected type and the Fourier series.
#grid(columns:(auto,1fr,auto),align:horizon,column-gutter:12pt,tag[Mathematical types],hair(),tag[1.000])
#v(1fr)
#block(width:100%,height:113pt)[
  #place(top+left,dy:49pt,text(size:69pt,tracking:-.034em,top-edge:"baseline",bottom-edge:"baseline")[Newsreader])
  #place(top+left,dy:111pt,text(size:71pt,style:"italic",fill:ox,top-edge:"baseline",bottom-edge:"baseline")[Math])
]
#v(1fr)
#lineproof("𝛼𝛽𝛾𝛿𝜀𝜗𝜆𝜉𝜑𝜓",63pt,gap:.038em)
#v(1fr)
#row(23pt)[$ K_t (theta)= 1/(2 pi) sum_(n in bb(Z)) e^(-n^2 t) e^(i n theta) $]
#waves()
#v(12pt)
#grid(columns:(1fr,auto),align:horizon,text(size:12.5pt,style:"italic")[The heat of a circle],tag[Caption · Text · Display])

#hpage(2,"The alphabet","A Greek hand")
#note[Start with the three movements in #emph[Newsreader Italic]. A long stroke dips below the line, a narrow arch turns back on itself, a fine stroke opens into a broad terminal. The Greek letters pick up each gesture at a different point.]
#lineproof("𝑎𝛼𝛽𝛾𝛿𝑒𝜀𝑓",69pt)
#v(1fr)
#lineproof("𝑣𝜈𝑥𝜒𝑝𝜌𝜙𝜓",69pt)
#v(1fr)
#head[The lowercase]
#row(27pt)[$ alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu $]
#row(27pt)[$ nu xi omicron pi rho sigma tau upsilon phi chi psi omega $]
#head[The capitals]
#row(26pt)[$ Alpha Beta Gamma Delta Epsilon Zeta Eta Theta Iota Kappa Lambda Mu $]
#row(26pt)[$ Nu Xi Omicron Pi Rho Sigma Tau Upsilon Phi Chi Psi Omega $]
#small[Read across the ruled lines. The Latin #emph[v] and Greek nu part at the entry stroke. The Greek chi descends well below the baseline of its Latin neighbour.]

#hpage(3,"Variants and weights","The second voice")
#note[The two phis meet the line differently. One begins with an open loop. The other takes a straight stroke through the bowl. At the smallest sizes, the tongue of beta pulls away from its stem so that light still passes through.]
#row(44pt)[$ epsilon epsilon.alt quad theta theta.alt quad kappa kappa.alt quad phi phi.alt $]
#row(44pt)[$ pi pi.alt quad rho rho.alt quad sigma ς quad Theta ϴ $]
#head[Upright]
#row(21pt)[$ upright(alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau upsilon phi chi psi omega) $]
#head[Bold italic]
#row(20pt)[$ bold(alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau upsilon phi chi psi omega) $]
#head[Bold upright]
#row(18pt)[$ bold(upright(Alpha Beta Gamma Delta Epsilon Zeta Eta Theta Iota Kappa Lambda Mu Nu Xi Omicron Pi Rho Sigma Tau Upsilon Phi Chi Psi Omega)) $]
#row(19pt)[$ bold(upright(alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau upsilon phi chi psi omega)) $]
#row(22pt,tone:ox)[$ nabla_mu V^nu = partial_mu V^nu + Gamma^nu_(mu lambda) V^lambda $]
#small[The diagonal in $nabla$ follows the stress of $Delta$ turned through half a revolution. Both signs keep a clear triangle in the middle.]

#hpage(4,"Optical masters","At reading distance")
#note[The same line appears three times at equal magnification. Watch the space inside theta, the width of the feet on omega, and the change in height between the crossbar of #emph[f] and the baseline.]
#for (i,label) in ("Caption · 7 pt","Text · 11 pt","Display · 34 pt").enumerate() {
  head(label)
  lineproof("𝑓𝛼𝛽𝜃𝜉𝜎𝜑𝜒𝜓Ω",51pt,cut:i)
  v(1fr)
}
#hair()
#v(1fr)
#head[At the design sizes]
#text(size:7pt)[For every $t > 0$ the function $K_t(theta)$ is smooth and $2 pi$-periodic. Its average is $1/(2 pi)$.]
#v(1fr)
#text(size:11pt)[For $t > 0$, the function $K_t(theta)$ is smooth and $2 pi$-periodic.]
#v(1fr)
#align(center,text(size:34pt)[$ partial_t K_t = partial_theta^2 K_t $])

#hpage(5,"A short reading","The heat of a circle")
Suppose we put one unit of heat at a single point on a wire bent into a circle of radius one. How much of it stays near that point? Write $theta$ for the angle from the source and $t$ for time. Choose units in which the diffusivity is one.
#v(1fr)
#head[The modes]
A wave with $n$ oscillations around the circle decays at a rate proportional to $n^2$. Pair the modes of opposite frequency and the temperature becomes a real series.
#v(1fr)
#row(17pt)[$ K_t (theta) = 1/(2 pi) (1 + 2 sum_(n=1)^infinity e^(-n^2 t) cos(n theta)). $]
#waves(h:97pt)
#grid(columns:(1fr,1fr,1fr),align:horizon,[$-pi$],align(center)[$0$],align(right)[$pi$])
#v(1fr)
#note[The first thirteen harmonics at $t=0.12$, $0.33$ and $1.15$, in order of decreasing peak height. The area under each curve is one.]
#head[What survives]
Every nonconstant mode eventually disappears. The temperature approaches the same value at every point. Integrating over the wire gives a check that works at every positive time.
#v(1fr)
#align(center,text(size:18pt,fill:ox)[$ integral_(-pi)^pi K_t(theta) dif theta = 1, quad lim_(t -> infinity) K_t(theta) = 1/(2 pi). $])

#hpage(6,"Analysis and construction","Across the seam")
#note[Cut the circle at the point opposite the source and lay it flat. The ends still communicate. A copy of the source at every multiple of the circumference accounts for every possible winding around the wire.]
#row(20pt)[$ K_t(theta) = 1/sqrt(4 pi t) sum_(k in bb(Z)) exp(- (theta - 2 pi k)^2/(4t)). $]
#head[A change of coordinates]
The heat equation also admits a finite approximation. At three equally spaced points the second difference, with spacing $h=2 pi / 3$, gives a symmetric matrix whose row sums vanish.
#v(1fr)
#row(19pt)[$ dif/(dif t) vec(u_0,u_1,u_2) = 1/h^2 mat(-2,1,1;1,-2,1;1,1,-2) vec(u_0,u_1,u_2). $]
#head[The spectrum]
#row(18pt)[$ lambda_j = cases(0 & j=0, -3/h^2 & j in {1,2}), quad
  sum_(j=0)^2 u_j(t)=sum_(j=0)^2 u_j(0). $]
#hair()
#v(1fr)
#small[Stretch tests for the root sign, accents, braces and nested delimiters]
#v(1fr)
#align(center,text(size:19pt,fill:ox)[$ sqrt(1+1/(1+x^2)) quad lr(⟨ x/y, a/b ⟩) quad overbrace(V ⊗ dots.h.c ⊗ V,n " copies") quad hat(f g) $])

#hpage(7,"Auxiliary alphabets","Cut into the stroke")
#note[In the double-struck alphabet, both uprights of H take a channel. The tail of Q carries its white line through the turn. Look for an opening in the dot of the lowercase i and in the ear of g.]
#lineproof("𝔹𝔻ℍ𝕄ℚ𝕩𝕘𝟚𝟛",52pt,gap:.024em)
#v(1fr)
#row(17pt)[$ bb(A B C D E F G H I J K L M N O P Q R S T U V W X Y Z) $]
#row(20pt)[$ bb(a b c d e f g h i j k l m n o p q r s t u v w x y z) $]
#row(21pt)[$ bb(0 1 2 3 4 5 6 7 8 9) quad ℼ ℽ ℾ ℿ ⅀ $]
#head[Sets and maps]
#row(21pt,tone:ox)[$ bb(N) subset bb(Z) subset bb(Q) subset bb(R) subset bb(C) $]
#row(16pt)[$ f: bb(R)^2 arrow.r bb(C), quad (x,y) arrow.r.bar x+i y $]
#head[Secondary voices]
#row(21pt)[$ cal(A B C L M) quad scr(A B C L M) quad frak(g h p q) quad sans(A B C) $]
#small[Newsreader supplies the Latin and the incised alphabet. STIX Two Math supplies script, roundhand, Fraktur, sans serif, monospace and many of the less frequent symbols.]

#hpage(8,"Details of composition","A long return")
#note[Compare #emph[f] with the integral. The terminals on the integral come from the same pen. For the taller drawing the extra distance goes into the stem, leaving the two hooks free to turn.]
#row(43pt)[$ f quad integral quad j quad integral.cont quad partial $]
#head[Default and upright integrals]
#row(16pt)[$ integral_0^1 f(x) dif x quad integral.cont_gamma f(z) dif z quad #h(14pt) #text(stylistic-set:3)[$ integral_0^1 f(x) dif x quad integral.cont_gamma f(z) dif z $] $]
#head[Scripts and marks]
#row(19pt)[$ f'(x) quad f_j^2 quad hat(f)(xi) quad vec(x_i^(j_k),y_i^(j_k)) quad dot.double(q) quad arrow(v) quad tilde(omega) $]
#row(17pt)[$ A ↪ B ⇔ C ↠ D quad a ≠ b ≤ c ≈ d quad x in X ∩ Y $]
#hair()
#v(1fr)
#note[The text face is Newsreader by Hugues Gentile and the Production Type team. This independent companion adds mathematical Greek and a new set of signs, operators and constructions. Each cut carries its own OpenType MATH table.]
#grid(columns:(auto,1fr,auto),column-gutter:10pt,align:horizon,
  tag[Newsreader Math], hair(),text(size:10pt,style:"italic",fill:ox)[SIL Open Font License 1.1])
