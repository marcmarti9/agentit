# Text

Detail for T1 to T12. The first half is interface text, the second is prose. Edit words without changing facts: keep every number, name, condition and warning that was there.

## Interface text

Write as if you were standing next to the person and they asked what the button does.

| Slop | Plain |
| --- | --- |
| Welcome back, Dana! Here's what's happening today | Repairs |
| Effortlessly manage your entire fleet | Bikes |
| Get started | Add a bike |
| Submit | Send quote |
| Oops! Something went wrong | The photo is larger than 10 MB. Choose a smaller one. |
| Something went wrong. Try again | Your card expired in March. Pay with another card. (button: Change card) |
| JOB-0412, AWAITING_PART, 00:45:00 | Dana's rear wheel, waiting for a spoke, 45 minutes |
| No data yet! | Repairs appear here when a customer books one. |
| Are you sure? | Delete the quote for Dana's bike? It cannot be recovered. |
| +20% | +20% on last week, 3 more |

### Words to delete (T3)

They fit any product, so they say nothing about this one. Delete the word; if the sentence is then empty, say what the thing does.

| English | Spanish |
| --- | --- |
| seamless, seamlessly | de forma fluida, de manera fluida |
| effortless, effortlessly | sin esfuerzo |
| supercharge, unleash, empower | potencia tu, impulsa tu |
| elevate your, take it to the next level | eleva tu, lleva al siguiente nivel |
| unlock your potential | desbloquea tu potencial |
| cutting-edge, next-generation | de vanguardia, de última generación |
| game-changing, revolutionary | revolucionario |

The literal use stays: electrical power ("potencia contratada"), unlocking an account or a door, raising a ramp.

Rules of thumb:

- Labels name the field and stop. Help appears only where people fail, in one line. Longer help goes behind a (?) that opens on click and on focus.
- Do not describe the interface: "Use the form below", "Here you can see".
- Do not calm people down. "Don't worry, your data is safe" raises the doubt it wants to remove. If there is a fact, give the fact: "Nothing is charged until you confirm."
- Do not explain how the thing was built or name internal parts. A thing goes by the name the person gave it or would say, not by its code. A reference they must quote on the phone stays, after the name.
- Time left is "5 minutes", not "04:58". A running clock is for timing something to the second.
- Put the difference first in a list of similar names, because the end gets cut on small screens.
- Short strings have no full stop. Sentences do.
- Quote a deadline as a date, not as "soon".
- A figure, review or customer name that is already there may be real. Ask before deleting it. If nobody can confirm it, say so in the report.

### Spanish

Signs that a Spanish interface was generated or translated word for word:

| Slop | Natural |
| --- | --- |
| Aceptar, Enviar, Proceder | Guardar cambios, Enviar presupuesto |
| ¡Bienvenido de nuevo, Marta! | Reparaciones |
| Potencia tu negocio con IA | Lo que hace: "Escribe la descripción a partir de las fotos" |
| Sin esfuerzo, sin complicaciones | Se borra |
| Lleva tus ventas al siguiente nivel | Se borra |
| Descubre todo lo que puedes hacer | Se borra, o el nombre de la función |
| No te preocupes, tus datos están a salvo | El hecho, si lo hay: "No se cobra hasta que confirmes" |
| Gestiona de forma sencilla y eficiente | Gestiona |
| Configuración Avanzada De Envíos | Opciones de envío |
| Tu solicitud ha sido procesada exitosamente | Presupuesto enviado |
| Por favor, introduzca un email válido | Falta la @ en el correo |
| Eliminar elemento | Eliminar presupuesto |

More signs in Spanish:

- Capitals On Every Word, copied from English titles.
- "exitosamente", "satisfactoriamente", "de manera efectiva", "robusto", "integral", "solución", "ecosistema", "experiencia" where a plain noun would do.
- "No es solo X, es Y", "Más que una herramienta", "Imagina un mundo donde".
- "Además", "Asimismo", "Cabe destacar", "En resumen" opening paragraph after paragraph.
- Gerunds stuck to the end: "..., permitiendo así", "..., garantizando".
- Mixing "tú" and "usted" in the same product. Pick one and keep it.
- A single exclamation mark at the end, without the opening one.
- Text that fits in English and breaks in Spanish. Leave about 30% more width.
- Dates and numbers in English format: "$1,200.50", "Dec 25".

## Prose

Release notes, help pages, emails, posts, pull requests. First find what the text has to tell and put it at the start. Then remove these patterns.

**Act on one sighting:**

- A contrast nobody asked for: "It's not a tool, it's a workflow." Say what it is. Keep the contrast when it corrects something the reader really believes.
- A closing line that repeats the paragraph: "And that changes everything."
- A run-up: "Here's the thing", "Let's dive in", "It's worth noting", "La verdad es que".
- A saying that sounds deep and says nothing: "Trust is the currency of teams."
- An objection invented to be answered: "You might think...".
- Broken-up drama: "Fast. Simple. Yours." Write one whole sentence.
- A question the text asks so it can answer itself: "The result? Fewer calls." Give the answer.
- A sentence that announces weight and holds no fact: "This has major consequences." Name the consequence.
- Leftovers of a chat: "Great question", "I hope this helps", "Let me know".
- Admitting there is no source and then guessing.

**Act when several appear together:**

- Groups of three. Count what there is; two or five are fine.
- Dashes joining clauses. A full stop usually works.
- Stock words: crucial, robust, seamless, delve, landscape, leverage, testament, vibrant, underscore, foster. In Spanish: crucial, clave, robusto, potenciar, fomentar, panorama, abordar.
- A phrase ending in -ing that adds importance: "highlighting its commitment to quality".
- Long ways to say "is" and "has": serves as, boasts, cuenta con, se erige como.
- Vague support: "experts say", "studies show", "se dice que". Name who and what, or cut it.
- Vague links: "associated with", "relacionado con". Say what the relation is if you know it.
- Bold on every item, a bold label with a colon in front of each bullet, capitals in headings, horizontal rules between sections.
- Things doing what people do: "the decision emerged", "the data tells us".
- Absolute words used for force: every, always, never, todos, siempre, nunca. Keep them only where they are literally true; otherwise say how many or when.
- Piles of caution: "could potentially perhaps". Keep the caution that is true, once.
- Three sentences in a row with the same opening or the same length.
- A heading followed by a sentence that repeats it.
- Text about the text: "In this section we will".

**Replying to someone:** answer first. Do not retell what they already know.

**Do not over-correct.** A passive, an adverb, a dash or the word "robust" can be right. Never remove a real doubt, a legal notice or a safety warning to sound more direct. A text with no marks and no point is still slop: it needs a fact, not another pass. If the writer gives you a sample of their own writing, the sample beats this list.

**Read it aloud** at the end. If you would not say it to a colleague, change it.
