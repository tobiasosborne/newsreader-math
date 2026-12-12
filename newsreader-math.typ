// Pick a companion by the size of the surrounding line. Each cut supplies
// its own script and scriptscript drawings via the OpenType ssty feature.
#let newsreader-math(body, caption-below: 9pt, display-from: 20pt) = {
  show math.equation: it => context {
    let family = if text.size < caption-below {
      "Newsreader Math Caption"
    } else if text.size >= display-from {
      "Newsreader Math Display"
    } else {
      "Newsreader Math"
    }
    set text(font: family, fallback: false)
    it
  }
  body
}
