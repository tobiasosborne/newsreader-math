#let paper=rgb("fbf8f0")
#let ink=rgb("1d2727")
#let ox=rgb("993d2b")
#let muted=rgb("526361")
#let rule=rgb("bcb7aa")
#let face=("Newsreader Math Caption","Newsreader Math","Newsreader Math Display")
#let roman="Newsreader 16pt"
#let hair(length:100%)=line(length:length,stroke:.44pt+rule)
#let tag(body)=text(size:9pt,weight:540, tracking:.118em,fill:ox,upper(body))
#let lineproof(row,sz,cut:2,gap:.049em,guide:true,shade:ink)={
 let xht=(.505,.476,.451).at(cut)
 let cap=(.704,.692,.683).at(cut)
 let base=sz*.79
 block(width:100%,height:sz*1.065)[
   #if guide {
     for y in (-.246,0,xht,cap) {
       place(top+left,dy:base - sz*y,line(length:100%,stroke:.31pt+if y==0 {rgb("ce8b79")}else{rgb("c0c8bf")}))
     }
   }
   #place(top+center,dy:base,text(font:face.at(cut),size:sz,top-edge:"baseline",bottom-edge:"baseline",fill:shade,tracking:gap,fallback:false,row))
 ]
}
