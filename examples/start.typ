#import "../newsreader-math.typ": newsreader-math
#set page(width: 149mm, height: auto, margin: 15mm)
#set text(font: "Newsreader 16pt", size: 11pt)
#show: newsreader-math
#text(22pt)[The shape of $Gamma(z)$]
#v(6pt)
For $Re(z) > 0$, the integral converges at both ends.
Integration by parts gives the recurrence on the right.
$ Gamma(z) = integral_0^infinity t^(z-1) e^(-t) dif t, quad
  Gamma(z+1) = z Gamma(z). $
#text(8pt)[Since $Gamma(1)=1$, we obtain $Gamma(n+1)=n!$ for every integer $n>=0$.]
