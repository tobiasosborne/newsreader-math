#import "press.typ": *
#import "../newsreader-math.typ": newsreader-math
#set page(width:520pt,height:296pt, margin:(x:23pt,y:19pt),fill:paper)
#set text(font:roman,fill:ink,size:11pt,fallback:false)
#show: newsreader-math
#let header(i,label)={
  grid(columns:(auto,1fr,auto),column-gutter:12pt,align:horizon,
   tag[Newsreader Math], hair(),text(size:11pt,style:"italic",fill:ox)[#label #h(6pt) #i])
  v(1fr)
}
#let row(sz,body)={set text(size:sz);align(center,body);v(1fr)}
#header("01","The Greek hand")
#lineproof("𝛼𝛽𝛾𝛿𝜀𝜗𝜆𝜉𝜑𝜓",74pt,gap:.038em)
#v(1fr)
#row(25pt)[$ alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau upsilon phi chi psi omega $]
#row(24pt)[$ Alpha Beta Gamma Delta Epsilon Zeta Eta Theta Iota Kappa Lambda Mu Nu Xi Omicron Pi Rho Sigma Tau Upsilon Phi Chi Psi Omega $]
#align(center,text(size:20pt,fill:ox)[$ epsilon.alt quad theta.alt quad kappa.alt quad pi.alt quad rho.alt quad ς quad phi.alt quad partial quad nabla $])
#pagebreak()
#header("02","Residues")
#row(30pt)[$ f^((n))(a) = (n!)/(2 pi i) integral.cont_gamma f(z)/(z-a)^(n+1) dif z $]
#row(21pt)[$ e^(i theta) = cos theta+i sin theta quad quad sum_(n=0)^infinity (z^n)/(n!)=e^z $]
#align(center,text(size:15pt,fill:ox)[$ f(z) quad f'(z) quad hat(f)(xi) quad f_j^2 quad f_(i j) quad sqrt(1-z^2) quad z in bb(C) $])
#pagebreak()
#header("03","Three optical sizes")
#for (i,label) in ("Caption · 7 pt","Text · 11 pt","Display · 34 pt").enumerate() {
  grid(columns:(94pt,1fr),align:horizon,
    text(style:"italic",size:13pt,fill:ox,label),
    lineproof("𝑓𝛼𝛽𝜃𝜉𝜎𝜑𝜒𝜓Ω",51pt,cut:i))
  if i < 2 {v(1fr)}
}
#pagebreak()
#header("04","Double-struck")
#lineproof("𝔹𝔻ℍ𝕄ℚℝ𝕩𝕘𝟚𝟛",55pt,gap:.026em,guide:false)
#v(1fr)
#row(21pt)[$ bb(A B C D E F G H I J K L M N O P Q R S T U V W X Y Z) $]
#row(23pt)[$ bb(a b c d e f g h i j k l m n o p q r s t u v w x y z) $]
#align(center,text(size:21pt,fill:ox)[$ bb(0 1 2 3 4 5 6 7 8 9) quad ℼ ℽ ℾ ℿ ⅀ $])
