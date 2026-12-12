"""Newsreader mathematical Greek. These are new drawings in the upright
construction plane. Each contour, including a cut or a counter, is explicit.
The stress, inclination, width, zones and exits are fitted for each master.
"""

from ink import Ink, ink, poly, rect
from master import grade, unite

# Outside first. A tuple or a second closed curve gives the inner spaces.
SHAPES = {
    "α": """M332 168 C274 49 226 -10 145 -10 C47 -10 1 77 1 209
 C1 373 79 486 209 486 C302 486 339 424 357 329
 C382 390 395 437 400 476 H478
 C459 417 422 332 368 239
 C389 100 407 64 446 64 C466 64 486 76 510 99 L528 73
 C499 32 451 -10 406 -10 C355 -10 344 62 332 168 Z
 M313 238 C300 370 272 433 202 433
 C130 433 92 358 92 226 C92 113 114 55 171 55
 C220 55 268 118 313 238 Z""",
    "β": """M0 -234 C7 -138 11 55 11 291 C11 578 60 728 244 728
 C343 728 410 671 410 584 C410 497 343 431 263 407
 C377 383 439 306 439 212 C439 83 344 -10 219 -10
 C176 -10 123 9 94 43 V-222 L14 -246 Z
 M98 110 C129 67 166 43 219 43 C300 43 345 106 345 210
 C345 326 297 381 205 381 L155 378 L156 427
 C261 436 320 480 320 581 C320 638 290 678 239 678
 C130 678 98 582 98 300 Z""",
    "γ": """M-20 354 C11 435 49 486 94 486 C149 486 193 411 227 290
 C248 215 259 160 267 101 C327 213 356 296 356 352
 C356 392 337 407 315 428 C317 461 340 486 376 486
 C412 486 433 456 433 406 C433 328 385 226 286 57 Q277 42 277 27
 C277 -37 277 -125 258 -188 C246 -228 226 -246 201 -246
 C181 -246 164 -230 164 -201 C164 -155 204 -88 204 -24
 C204 52 161 201 127 284 C97 359 79 392 58 392
 C43 392 23 369 2 336 Z""",
    "δ": """M186 475 C111 542 84 571 84 618 C84 688 165 728 258 728
 C343 728 394 703 394 658 C394 626 366 609 327 608
 C307 662 283 681 237 681 C197 681 163 665 163 635
 C163 603 193 578 264 518 C362 435 415 366 415 244
 C415 94 331 -10 195 -10 C72 -10 0 72 0 207
 C0 341 69 442 186 475 Z
 M225 438 C131 408 92 338 92 213 C92 106 124 41 202 41
 C287 41 322 107 322 223 C322 316 283 377 225 438 Z""",
    "ε": """M120 262 C61 286 35 319 35 366
 C35 442 101 486 213 486 C305 486 357 449 357 408
 C357 380 333 356 293 353 C268 416 238 438 187 438
 C144 438 119 411 119 371
 C119 317 164 287 245 290 L269 291 L268 251
 C144 245 92 214 92 145 C92 85 139 55 209 55
 C270 55 320 84 364 127 L387 102
 C344 34 268 -10 177 -10 C78 -10 2 37 2 123 C2 189 41 236 120 262 Z""",
    "ϵ": """M97 224 C100 95 158 54 240 54 C291 54 330 64 379 89
 L393 59 C342 10 273 -10 215 -10 C79 -10 4 74 4 218
 C4 380 107 486 260 486 C317 486 356 479 393 465
 L370 399 C331 417 296 425 245 425 C161 425 111 377 99 280
 L337 283 V224 Z""",
    "ζ": """M337 702 C242 669 163 676 127 712 L111 728 L76 702
 C90 640 133 616 247 623 C82 522 4 389 4 238
 C4 110 64 40 177 6 C260 -19 311 -38 311 -97 C311 -153 268 -190 208 -190
 C165 -190 138 -166 118 -125 C84 -125 54 -143 54 -177
 C54 -222 115 -246 184 -246 C302 -246 382 -178 382 -69
 C382 31 302 69 219 99 C127 132 95 182 95 280
 C95 432 178 539 358 666 Z""",
    "η": """M-69 344 C-42 450 5 486 102 486 Q116 486 128 480
 L107 321 C185 435 250 486 324 486 C404 486 437 436 437 336
 V-227 L353 -246 L345 -236 V311
 C345 391 330 421 283 421 C235 421 170 359 134 253
 C124 226 119 196 119 144 V0 H29 L34 410 C-3 409 -30 381 -57 338 Z""",
    "θ": """M232 728 C371 728 443 605 443 373
 C443 127 352 -10 208 -10 C70 -10 0 111 0 346
 C0 591 88 728 232 728 Z
 M94 395 H350 C348 576 315 677 226 677
 C137 677 100 579 94 395 Z
 M93 342 C94 137 130 41 214 41 C306 41 346 145 350 342 Z""",
    "ι": """M-17 366 C21 435 82 486 135 486 C159 486 170 474 169 449
 L158 100 C157 72 166 61 181 61 C206 61 235 78 271 104
 L288 80 C243 24 179 -10 125 -10 C79 -10 66 8 68 60
 L79 410 C49 400 24 377 3 348 Z""",
    "κ": """M-67 345 C-43 443 7 486 97 486 Q114 486 132 480 L114 266
 C213 340 294 486 379 486 C421 486 448 464 448 428
 C448 389 424 364 384 360 C367 384 354 397 339 397
 C312 397 287 360 224 302 C292 193 363 59 409 59
 C431 59 450 78 469 100 L490 75 C464 24 422 -10 379 -10
 C317 -10 289 16 153 240 L119 213 V0 H30
 L34 410 C-9 410 -34 378 -54 338 Z""",
    "λ": """M-37 0 C8 57 141 300 194 418
 C148 595 134 649 94 649 C73 649 56 632 36 605 L14 627
 C45 685 83 728 135 728 C204 728 224 671 278 466
 C343 215 388 62 439 62 C463 62 483 80 499 105 L520 81
 C497 30 452 -10 404 -10 C320 -10 293 55 219 329
 L53 0 Z""",
    "μ": """M24 476 H118 V176 C118 94 137 59 191 59 C246 59 307 113 331 218
 C344 275 348 379 348 476 H440 V112 C440 75 447 61 469 61
 C497 61 521 80 543 101 L558 78 C525 28 473 -10 423 -10
 C367 -10 347 36 346 115 C300 20 232 -10 177 -10 C145 -10 123 1 105 27
 C108 -54 109 -159 116 -224 L28 -246 L16 -235
 C23 -118 24 -14 24 99 Z""",
    "ν": """M-17 365 C9 438 53 486 105 486 C166 486 177 446 195 371
 C216 285 232 202 246 100 C314 198 359 287 359 348
 C359 385 348 403 328 429 C330 470 361 486 393 486
 C431 486 450 456 450 410 C450 312 358 181 215 -9 L166 -9
 C144 130 119 296 87 378 C69 425 44 408 4 347 Z""",
    "ξ": """M193 462 C135 482 105 511 105 553
 C105 581 119 604 149 628 C106 639 81 663 69 704
 L100 729 C144 686 223 683 346 705 L357 682 L340 643
 C299 632 265 637 230 638 C192 623 177 598 177 571
 C177 515 230 495 331 486 L327 435 C180 427 95 371 95 250
 C95 161 146 117 239 87 C340 54 389 19 389 -74
 C389 -184 303 -246 199 -246 C112 -246 50 -216 50 -173
 C50 -143 78 -124 115 -124 C136 -168 164 -194 216 -194
 C275 -194 318 -154 318 -102 C318 -54 283 -32 188 -3
 C62 35 3 101 3 210 C3 344 84 421 193 462 Z""",
    "π": """M-14 348 C14 441 61 480 159 480 L422 477 C514 476 537 480 558 495
 L575 487 C561 420 535 403 465 403 H420 V110
 C420 74 428 62 448 62 C477 62 498 79 530 106 L548 81
 C510 30 453 -10 404 -10 C348 -10 325 14 327 86
 L338 405 L189 408 C184 286 178 130 159 0 H58
 C90 128 111 287 120 410 C64 410 33 389 1 340 Z""",
    "ρ": """M-1 -239 V191 C-1 359 78 486 228 486
 C355 486 432 388 432 244 C432 91 344 -10 215 -10 C157 -10 112 18 86 64
 L95 -217 L11 -246 Z
 M90 187 C90 102 139 43 213 43 C303 43 339 117 339 243
 C339 365 305 433 226 433 C136 433 90 340 90 187 Z""",
    "ϱ": """M-1 -17 V191 C-1 359 78 486 228 486
 C355 486 432 388 432 244 C432 91 344 -10 215 -10 C157 -10 112 18 86 64
 C84 -113 133 -169 221 -169 C268 -169 311 -147 339 -122
 L361 -146 C327 -203 266 -246 188 -246 C72 -246 -1 -168 -1 -17 Z
 M90 187 C90 102 139 43 213 43 C303 43 339 117 339 243
 C339 365 305 433 226 433 C136 433 90 340 90 187 Z""",
    "σ": """M221 486 L444 476 C487 474 526 479 555 491 L565 484
 C552 425 531 404 463 404 L371 407 C418 369 439 310 439 240
 C439 87 351 -10 210 -10 C80 -10 0 83 0 234
 C0 383 88 486 221 486 Z
 M92 237 C92 111 131 42 215 42 C308 42 347 118 347 244
 C347 351 315 434 216 434 C132 434 92 355 92 237 Z""",
    "ς": """M360 342 C339 410 304 434 248 434 C149 434 95 351 95 222
 C95 96 151 64 259 36 C351 12 394 -16 394 -90
 C394 -168 302 -243 202 -246 L184 -212
 C266 -189 324 -154 324 -116 C324 -76 286 -67 197 -43
 C61 -7 0 52 0 203 C0 354 111 486 258 486
 C353 486 422 457 422 403 C422 364 400 344 360 342 Z""",
    "τ": """M-20 346 C3 441 55 480 156 480 L371 477
 C405 477 433 479 460 495 L476 487 C461 420 425 404 369 404 H269
 L268 118 C268 74 280 60 308 60 C334 60 359 73 390 99 L408 74
 C367 23 313 -10 255 -10 C197 -10 174 19 175 89 L185 407
 C57 418 34 396 -4 339 Z""",
    "υ": """M-37 372 C-7 438 37 486 96 486 C135 486 153 459 144 402
 C125 291 104 213 104 160 C104 84 135 44 206 44
 C303 44 357 168 357 294 C357 354 338 387 298 414
 C301 460 328 486 367 486 C420 486 437 424 437 335
 C437 135 342 -10 183 -10 C69 -10 14 51 14 165
 C14 246 49 371 49 394 C49 427 18 399 -18 352 Z""",
    "φ": """M193 462 C125 404 95 327 95 235 C95 115 148 55 251 42
 L252 244 C252 392 324 486 438 486 C546 486 611 394 611 270
 C611 117 516 12 340 -7 L344 -223 L263 -246 L250 -237
 V-8 C84 5 1 77 1 215 C1 341 69 432 178 487 Z
 M340 42 C457 58 516 147 516 270 C516 377 481 430 423 430
 C366 430 340 378 340 271 Z""",
    "ϕ": """M255 705 L333 728 L347 721 L345 481
 C502 467 599 387 599 246 C599 107 494 6 344 -6
 V-226 L265 -246 L251 -239 L254 -7 C97 6 0 94 0 233
 C0 379 103 467 254 482 Z
 M254 432 C144 422 94 340 94 238 C94 131 143 57 254 43 Z
 M345 433 V42 C459 56 505 133 505 242 C505 354 458 418 345 433 Z""",
    "χ": """M-17 366 C5 430 44 486 99 486 C179 486 220 371 276 205
 C331 312 395 486 471 486 C501 486 521 469 521 439
 C521 415 507 389 481 375 C466 390 454 398 442 398
 C406 398 343 248 296 151
 C366 -65 399 -173 454 -173 C477 -173 499 -155 522 -128 L544 -151
 C517 -211 475 -246 426 -246 C343 -246 302 -137 237 55
 C187 -50 116 -246 47 -246 C11 -246 -4 -225 -4 -195 C-4 -162 17 -143 45 -130
 C58 -148 66 -153 80 -153 C116 -153 171 16 215 113
 C153 292 122 407 75 407 C52 407 28 386 5 352 Z""",
    "ψ": """M-26 348 C-2 434 48 486 113 486 C155 486 174 466 174 425
 C174 359 151 309 151 219 C151 118 201 54 290 43 L294 705
 L372 728 L385 719 L382 43 C480 52 536 146 536 277
 C536 347 520 386 484 415 C484 460 508 486 547 486
 C611 486 626 422 626 316 C626 132 536 10 382 -7 V-225
 L302 -246 L289 -238 L290 -7 C151 2 58 77 58 201
 C58 286 81 353 81 389 C81 413 74 422 60 422
 C41 422 19 396 -8 337 Z""",
    "ω": """M164 471 C112 411 86 301 86 213 C86 112 119 51 181 51
 C239 51 285 104 285 190 C285 232 275 269 275 311
 C275 348 305 378 349 378 L367 362 C372 300 353 239 353 182
 C353 95 399 51 450 51 C516 51 555 125 555 225
 C555 349 520 423 473 470 L492 488 C594 446 646 342 646 219
 C646 83 581 -10 471 -10 C405 -10 351 27 315 112
 C282 30 225 -10 153 -10 C57 -10 -4 62 -4 195 C-4 315 47 433 145 487 Z""",
    "ϑ": """M-6 226 C28 294 66 319 100 319 C145 319 170 288 179 221
 C191 110 209 52 274 52 C355 52 400 167 400 366
 C348 345 315 339 271 339 C151 339 95 412 95 523
 C95 650 171 728 275 728 C421 728 492 599 492 384
 C492 117 400 -10 258 -10 C155 -10 112 43 102 171
 C98 233 88 245 75 245 C54 245 37 232 14 210 Z
 M398 411 C391 597 340 679 260 679 C202 679 175 627 175 551
 C175 452 218 397 310 397 C333 397 365 403 398 411 Z""",
    "ϰ": """M-1 365 C18 433 56 486 106 486 C167 486 186 438 219 274
 C288 436 329 486 397 486 C440 486 458 465 458 438
 C458 409 440 383 407 376 C392 394 381 402 363 402
 C333 402 300 357 253 267 C308 253 330 199 359 131
 C378 84 393 61 418 61 C438 61 458 78 477 102 L497 81
 C468 22 427 -10 379 -10 C313 -10 300 49 261 153
 C247 189 231 209 210 214 C150 67 114 -10 48 -10
 C16 -10 1 10 1 39 C1 69 20 85 48 96
 C59 80 66 75 79 75 C103 75 123 126 158 215
 C128 307 113 404 69 404 C55 404 31 385 19 350 Z""",
    "ϖ": """M-22 360 C12 444 55 482 147 482 L560 478
 C603 477 643 483 665 500 L684 493 C663 426 639 411 582 409 L552 409
 C615 363 647 298 647 219 C647 80 577 -10 471 -10
 C413 -10 357 26 321 102 C286 30 230 -10 151 -10
 C53 -10 0 80 0 197 C0 279 37 358 114 410 C58 407 31 394 -7 349 Z
 M201 412 C131 384 87 307 87 206 C87 109 118 49 182 49
 C244 49 288 92 288 172 C288 219 276 248 276 277
 C276 311 310 335 349 333 L367 320 C371 279 352 231 352 166
 C352 81 402 49 454 49 C520 49 559 112 559 223
 C559 312 524 383 452 409 Z""",
    "∂": """M94 625 C149 700 212 731 282 731 C414 731 488 600 488 401
 C488 148 381 -10 209 -10 C76 -10 0 76 0 210
 C0 360 94 467 221 467 C299 467 350 434 389 371
 C390 552 334 663 236 663 C193 663 151 647 116 605 Z
 M387 300 C344 372 300 411 240 411
 C148 411 95 329 95 202 C95 98 133 41 211 41 C306 41 375 146 387 300 Z""",
}


def counters(d):
    pieces = list(ink(d).parts())
    return pieces[0].orient() + sum((part.orient().reverse() for part in pieces[1:]), Ink())


def tune(m):
    # Regular and bold expand predominantly across the stem. The increase
    # along y is intentionally smaller to keep the counters open.
    open_ratio = (m.xh - 476) / 32
    stroke = (m.weight - 400) / 255
    opt = max(-1, min(1, (11 - m.size) / (5 if m.size < 11 else 17)))
    # Fit the bowl widths to the source rather than assuming a nominal width axis.
    sx = (1 if m.it else 1.095) * (
        1 + 0.103 * min(1, open_ratio)
        if open_ratio > 0
        else 1 + (0.145 if m.it else 0.099) * max(-1, open_ratio)
    )
    sx *= 1 + 0.117 * stroke
    sy = m.xh / 476
    dx = 25 * stroke + (0.6 if m.it else 1.5)
    dy = (12 if opt < 0 else 5) * opt + 10 * stroke + (0 if m.it else 2)
    return sx, sy, dx, dy


def lowercase(m, ch):
    if ch == "ο":
        return m.outline("o")
    path = SHAPES[ch]
    if ch == "ϖ" and m.bold:
        path = path.replace("M-22 360 C12 444 55 482", "M-57 360 C-18 444 55 482").replace(
            "31 394 -7 349", "8 394 -42 349"
        )
    if ch == "β":
        # Leave air between the spine and the inner tongue in small bold.
        tip = 155 + max(0, round((m.weight - 400) * 0.115))
        path = path.replace("L155 378 L156 427", f"L{tip} 378 L{tip + 1} 427")
    p = counters(path)
    sx, sy, dx, dy = tune(m)
    dx *= 0.81 if ch in "ξωζεπ" else 1
    dy *= 0.91 if ch in "ξωζεπ" else 1
    p = grade(p, dx, dy)

    def zone(y):
        # A normal offset changes both the weight and the envelope. Return
        # the two edges of the bowl to the same overshoot as Newsreader o.
        # Move the adjacent handles by the same amount at either joint.
        t = max(0, min(1, (y - 94) / 288))
        y += dy * (1 - 2 * t * t * (3 - 2 * t))
        if y > 476:
            return m.xh + (y - 476) * (m.asc - m.xh) / 252
        if y < 0:
            return y * m.desc / 246
        return y * sy

    q = Ink()
    slant = m.angle if ch not in "αχγυ" else m.angle * (0.65 if ch == "υ" else 0.92)
    q.value = [
        (op, tuple((sx * x + slant * zone(y), zone(y)) for x, y in pts)) for op, pts in p.value
    ]
    return unite(q)


SAME = dict(zip("ΑΒΕΖΗΙΚΜΝΟΡΤΧ", "ABEZHIKMNOPTX"))
GREEK = "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩαβγδεζηθικλμνξοπρςστυφχψωϑϴϕϖϰϱϵ∇∂Ϝϝ"


def sizes(m):
    # Infer the actual stroke dimensions of H and its serif from the source.
    h = sorted(m.raw("H").parts(), key=lambda z: z.height)
    hair = h[0].height
    upright = h[1].xf(c=-m.angle)
    pts = [row[1][-1] for row in upright.value if row[1]]
    # The longest straight segments are the inside and outside stem edges.
    edges = sorted(
        [(abs(a[1] - b[1]), (a[0] + b[0]) / 2) for a, b in zip(pts, pts[1:] + pts[:1])],
        reverse=True,
    )
    t = abs(edges[0][1] - edges[1][1])
    serif = sorted(y for x, y in pts if 1 < y < 100)[0]
    return t, hair, serif


def own_upper(m, ch):
    t, hair, serif = sizes(m)
    H = m.cap
    sx, sy, dx, dy = tune(m)
    ratio = min(1.09, max(0.94, m.outline("O").width / (690 if m.it else 703)))

    # Inclination is applied only once. The shared Latin components are
    # already oblique in the italic source, hence the intermediate shear.
    def raw(c):
        return [z.xf(c=-m.angle) for z in m.raw(c).parts()]

    def finish(p):
        return unite(p.xf(c=m.angle))

    if ch in "ΛΔ∇":
        A = max(raw("A"), key=lambda p: p.height)
        if ch == "Λ":
            return finish(A)
        # Intersect the uninterrupted legs at the base, without a Latin foot.
        w = 666 * ratio
        tip = max(14, t * 1.17 - hair * 0.54)
        right = 1.09 * t
        thin = hair * 1.13
        q = tip / 2
        y = H + 9
        m1 = (w * 0.5 - q) / y
        i = (right + thin - tip) / (2 * m1)
        p = poly((0, 0), (w / 2 - q, y), (w / 2 + q, y), (w, 0))
        counter = poly(
            (m1 * hair + thin, hair), (w - m1 * hair - right, hair), (m1 * (y - i) + thin, y - i)
        )
        p += counter.reverse()
        if ch == "∇":
            p = p.rotate(180).move(y=H)
        return finish(p)
    if ch in "ΓϜ":
        if ch == "Ϝ":
            return m.outline("F")
        rows = raw("F")
        head = max(rows, key=lambda a: a.box[2])
        return finish(unite(max(rows, key=lambda a: a.height), head))
    if ch == "Π":
        columns = sorted(raw("H"), key=lambda p: p.height)[1:]
        p = unite(*columns)
        x, y, X, Y = p.box
        return finish(unite(p, rect(x + 121, H - hair, X - 121, H)))
    if ch in "Θϴ":
        p = m.outline("O").xf(c=-m.angle)
        cx = (p.box[0] + p.box[2]) / 2
        if ch == "ϴ":
            return finish(
                unite(
                    p, rect(p.box[0] + t * 0.5, (H - hair) / 2, p.box[2] - t * 0.5, (H + hair) / 2)
                )
            )
        q = min(166 * ratio, (p.width - 2 * t) / 2 - 36)
        z = serif * 0.8 + 12
        h = hair * 0.5
        a = 95 + serif * 0.4
        bar = poly(
            (-q, a),
            (z - q, a),
            (z - q + 13, h),
            (q - z - 13, h),
            (q - z, a),
            (q, a),
            (q, -a),
            (q - z, -a),
            (q - z - 13, -h),
            (z - q + 13, -h),
            (z - q, -a),
            (-q, -a),
        )
        return finish(p + bar.move(cx, H * 0.517))
    if ch == "Ξ":
        top = min(raw("T"), key=lambda a: a.height)
        top = top.fit(574 * ratio, top.height * 0.702).center(0)
        top = top.move(y=H + 27 - top.box[3])
        low = top.rotate(180).move(y=H)
        ext = min(raw("E"), key=lambda q: abs((q.box[1] + q.box[3]) / 2 - H * 0.52))
        arm = ext.move(-ext.box[2] + 191 * ratio, H / 2 - (ext.box[1] + ext.box[3]) * 0.5)
        return finish(top + low + unite(arm, arm.xf(a=-1)))
    if ch == "Σ":
        return finish(sum_body(686 * ratio, H, t, hair, serif))
    if ch == "Υ":
        p = ink("""M4 668 C4 696 33 714 74 714 C220 714 312 568 345 370
          C384 581 460 714 605 714 C645 714 669 697 669 668
          C669 636 654 611 627 602 C600 627 575 640 546 640
          C457 640 390 486 390 299 L390 62 L479 38 V0 H196 V38 L285 62
          V299 C285 487 218 640 127 640 C99 640 75 627 46 602 C19 611 4 636 4 668 Z""")
        p = grade(p, dx * 1.18, dy).fit(680 * ratio, H + 23)
        return finish(p.move(y=-p.box[1]))
    if ch == "Φ":
        p = m.outline("I").xf(c=-m.angle).center(0)
        bowl = m.outline("O").xf(c=-m.angle).fit(733 * ratio, H * 0.674).center(0, H / 2)
        if dx > 12:
            bowl = grade(bowl, -dx * 0.48, 0)
        return unite(p.xf(c=m.angle), bowl.xf(c=m.angle), counters=2)
    if ch == "Ψ":
        stem = m.outline("I").xf(c=-m.angle).center(0)
        arm = ink("""M-12 236 C143 236 205 293 215 453 L218 500
           C227 633 276 698 393 708 L405 662
           C345 642 333 595 327 511 L321 432
           C308 256 193 174 -12 174 Z""")
        top = grade(arm, dx * 1.1, dy).xf(a=ratio, d=H / 692)
        return finish(unite(stem, top, top.xf(a=-1)))
    if ch == "Ω":
        q = ink("""M224 68 C90 142 30 242 30 383 C30 571 161 702 368 702
           C575 702 705 580 705 388 C705 240 627 139 512 68
           L640 68 L693 180 L739 196 L712 -17 H679 L651 0 H434 L425 66
           C537 115 598 221 598 390 C598 552 527 639 369 639
           C213 639 137 546 137 390 C137 221 198 116 310 66
           L301 0 H84 L56 -17 H23 L-4 196 L42 180 L100 68 Z""")
        # Move the tips of the serifs out and slightly down as the bowl
        # grows. The two triangular inlets must never turn into counters.
        gap = max(0, dx - 0.5) * 1.48

        def toe(x, y):
            if y in (180, 196):
                return x + (-gap if x < 340 else gap), y - gap * 0.55
            if y == 68 and x in (100, 640):
                return x + (-gap * 0.57 if x < 340 else gap * 0.57), y
            return x, y

        q.value = [(op, tuple(toe(*pt) for pt in pts)) for op, pts in q.value]
        q = grade(q, dx * 0.79, dy).fit((739 + gap * 1.52) * ratio, H + 28)
        return finish(q.move(y=H + 10 - q.box[3]))
    raise ValueError(ch)


def sum_body(w, h, t, r, s):
    # Small, bevelled pennants derived from E, T and Z. Heavier diagonal
    # above the axis. Lower foot escapes to the right a little farther.
    t = t * 1.18
    turn = h * 0.484
    a = w * 0.532
    flag = max(8, s * 0.85)
    rise = h * 0.275
    lean = w * 0.097
    return poly(
        (24, h),
        (w - 131, h),
        (w - 84, h + s * 0.77),
        (w - 84 + flag, h + s * 0.77),
        (w - 34, h - rise),
        (w - 42 - s, h - rise - 3),
        (w - 84 - lean, h - r),
        (36 + t * 1.38, h - r),
        (a + t * 0.91, turn + 16),
        (52 + r * 1.84, r),
        (w - 141, r),
        (w - 49, rise + 2),
        (w - 6, rise),
        (w - 45, -s * 0.85),
        (w - 45 - flag, -s * 0.85),
        (w - 110, 0),
        (4, 0),
        (4, s * 0.92),
        (a, turn),
        (24, h - s),
    )


def draw(m, ch):
    if ch in SAME:
        return m.outline(SAME[ch])
    if ch == "ϝ":
        p = ink(
            "M-28 416 L64 474 H369 L387 491 H406 V348 H373 L349 421 H112 V240 H286 L306 291 H334 V139 H306 L286 187 H112 V-218 L34 -240 L22 -230 V395 L-28 384 Z"
        )
        return unite(grade(p, *tune(m)[2:]).xf(c=m.angle))
    if ch.isupper() or ch == "∇":
        return own_upper(m, ch)
    return lowercase(m, ch)


def extended(b, m):
    """Match the monotonic Greek precomposites in the auxiliary repertoire."""
    from unicodedata import normalize

    from ink import repeat

    acute = m.outline("´").fit(153, 170)
    dia = m.outline("¨")
    combined = repeat(m.outline(".").fit(91, 91), 2, 301).center(0, 0) + acute.fit(119, 163).center(
        9, 39
    )
    for ch in "ΆΈΉΊΌΎΏΐΪΫάέήίΰϊϋόύώ":
        base, *marks = normalize("NFD", ch)
        g = b[base]
        cap = base.isupper()
        w = g.width
        x = w * 0.5 + (w * 0.054 if base == "υ" else 0)
        p = g.outline
        if cap and len(marks) == 1 and marks[0] == "\u0301":
            a = acute.fit(124, 163)
            side = 0 if base == "Α" else (90 if base == "Ο" else 149)
            q = a.move(17 - a.box[0], m.cap + 13 - a.box[3])
            p = p.move(side)
            w += side
        else:
            a = combined if len(marks) == 2 else acute if marks[0] == "\u0301" else dia
            h = m.cap + 80 if cap else m.xh + 72
            q = a.center(x + (29 if a == acute else 0)).move(y=h - a.box[1])
            extra = max(0, (a.width + 33 - w) * 0.5)
            if extra:
                p = p.move(extra)
                q = q.move(extra)
                w += 2 * extra
        b.set(ch, p + q, w, "Cut / accented Greek " + base, accent=w * 0.5)
        b.feats["ssty"].pop(b.n(ch), None)
    for ch, q in [("΄", acute), ("΅", combined)]:
        b.set(
            ch,
            q.move(38 - q.box[0], m.xh + 75 - q.box[1]),
            q.width + 76,
            "Newsreader / Greek marks",
        )
    for ch, base in [("϶", "ϵ"), ("ϒ", "Υ")]:
        g = b[base]
        p = g.outline.xf(a=-1, x=g.width) if ch == "϶" else g.outline
        b.set(ch, p, g.width, "Cut / Greek symbol", accent=g.width / 2)
        b.feats["ssty"].pop(b.n(ch), None)
