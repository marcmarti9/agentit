# Text

Detail for T1 to T13, the words on a screen. Longer text is in [writing.md](writing.md). Edit words without changing facts: keep every number, name, condition and warning that was there.

## Interface text

Write as a professional who respects the reader's time: neither a friend chatting nor a manual. The fewest words that still say all that is needed to understand it and act. Do not explain what nobody would ask. On the way to a payment, "You will pay with Stripe. We never see your card" becomes "Go to payment".

| Slop | Plain |
| --- | --- |
| Welcome back, Dana! Here's what's happening today | Repairs, or 5 repairs today |
| Effortlessly manage your entire fleet | Bikes |
| Get started | Add a bike |
| Submit | Send quote |
| Oops! Something went wrong | The photo is larger than 10 MB. Choose a smaller one. |
| Something went wrong. Try again | Your card expired in March. Pay with another card. (button: Change card) |
| JOB-0412, AWAITING_PART, 00:45:00 | Dana's rear wheel, waiting for a spoke, 45 minutes |
| No data yet! | Repairs appear here when a customer books one. |
| Are you sure? | Delete the quote for Dana's bike? It cannot be recovered. |
| +20% | +20% on last week, 3 more |

### What a short text may not leave out (T13)

Work in this order. It gives the shortest text that is still true:

1. Look at what the action does: the handler, the state it changes, the existing strings. A screenshot does not show behaviour. If a fact that changes the decision is missing, ask one question, or flag it outside the interface. Never fill it in.
2. Write the button: the real action and its target. Asking to join is not joining, closing is not declining, and opening a list of formats is not exporting. Keep the product's own terms, capitals and shortcuts, and what the platform does: an ellipsis when another choice follows, for example.
3. Cover the body and read only the title, the values and the buttons. If nobody could be wrong, there is no body. If they could, add that fact, where it is read before pressing, and stop. An empty slot is removed, not filled.
4. Compare with the facts from step 1: who, how many, how much, until when, how to go back. Check that shortening did not promise more: "admins can read your drafts while your account is suspended" is not "admins can read your drafts". Then remove what is said twice.

Only the lines that apply to this screen:

| Moment | What can surprise | Example |
| --- | --- | --- |
| Export, or act on many | Ticked rows, this page, every match or everything; hidden fields; format; who receives it, how and until when | Export all 280 customers. The CSV includes their email. |
| Delete | Trash or gone; who can bring it back and until when; what stays | Move to trash. You can restore it until 30 January. |
| Cancel a plan | When access ends, if it renews, if money comes back, what is still owed: four different facts | Pro works until 31 January and will not renew. No refund. The $12 invoice is still due on 1 February. |
| Invite, share, change a role | What they can see and do, and what they cannot; the role, the price of the seat and having signed in are three things; when it starts. One rule per case if the powers change | Jo can edit every project and spend credits. No extra cost. |
| Empty list | Nothing yet, nothing matches or could not load | No project matches these filters. (button: Clear filters) |
| After doing it | Saving, sent and delivered are different; how long Undo lasts | Sending to Lee in 10 seconds. (button: Undo) |
| Ask for a permission | What it is for, whether it is optional and the other way to do it | The camera reads the code on the frame. You can also type it. |
| A time limit | What starts the clock and what ends | The link works for 7 days. Access lasts 30 days from when Jo accepts. |
| Error | What failed, what was kept if you know it, how to go on | The photo did not upload. Your text is saved. |

Never write a retry, a countdown, an undo or a button that the product does not have, nor a cause you only suppose. If the cause is unknown, say what is safe: "Not saved. Your text is still here."

Button names that say the difference:

| Vague | Clear |
| --- | --- |
| Save | Save as new, or Replace the original |
| Continue (it hands over the job and leaves) | Assign and leave |
| Allow | Allow once, Always allow |
| Edit event | This event, This and the next ones, All |
| Remove | Remove from the home screen, or Delete the app |
| Yes, No (closing with changes) | Save, Close without saving, Keep editing |

If no label can explain the action, the problem is the screen. Say so apart from the text.

In Spanish: "Exportar los 280 clientes", "Pro funciona hasta el 31 de enero y no se renueva", "Mover a la papelera", "Ningún proyecto cumple estos filtros".

This does not bring back the explanations T1 removes. A rename box needs its title, the name and "Rename". A text that is already right stays as it is.

Change a text in the file it comes from (translations, content, a property), in every language there is, not in the screen that shows it. Keep the keys, variables, plurals, accessible names, legal wording and typed confirmations. Write whole sentences, never pieces joined in the code: other languages need another order. Try it with 0, 1 and many, with an empty value and with a long name.

What to hand over: in a build, the text changed in place. If only the copy was asked for, one version in the order of the screen, with no comments or empty slots. In a review, which text can go, and for what stays, the mistake it prevents. Ideas for redesign go apart.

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
- A label that people match with a real thing (a port, a cabinet, a box) copies it exactly, capitals included.
- A menu item and the heading it leads to use the same words.
- The texts a component brings by itself ("No rows", "Choose file") are in the product's language too.
- What leaves the screen, such as a copied summary or a shared message, is read without it: who, when, where, how much and what comes next.
- Sample data is marked once per page, not on every card, and does not use the names every model picks (Priya, Marcus, Acme, Northwind).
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
