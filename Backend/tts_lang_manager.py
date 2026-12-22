# Copyright 2026 Reksmei Arkadiusz-Davidavic
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Localized welcome, pre-attempt target callout, and outro templates across 7 languages."""

# Welcome Messages
swedish_welcome_messages = [
    "Hej {player_name}, välkommen till AI hockeyutmaningen. Låt oss komma igång!", 
    "Välkommen till AI hockeyutmaningen {player_name}, dags att visa dina färdigheter!", 
    "Visa oss vad du går för {player_name}!",
    "Det är dags nu {player_name}! Visa oss dina hockeykunskaper!"
]

norwegian_welcome_messages = [
    "Hei {player_name}, velkommen til AI hockeyutfordringen. La oss komme i gang!", 
    "Velkommen til AI hockeyutfordringen {player_name}, på tide å vise dine ferdigheter!", 
    "Vis oss hva du går for {player_name}!",
    "Det er på tide nå {player_name}! Vis oss dine hockeyferdigheter!"
]

danish_welcome_messages = [
    "Hej {player_name}, velkommen til AI hockeyudfordringen. Lad os komme i gang!", 
    "Velkommen til AI hockeyudfordringen {player_name}, på tide at vise dine færdigheder!", 
    "Vis os hvad du går for {player_name}!",
    "Det er på tide nu {player_name}! Vis os dine hockeyfærdigheder!"
]

polish_welcome_messages = [
    "Cześć {player_name}, witaj w wyzwaniu hokejowym AI. Zaczynajmy!",
    "Witaj w wyzwaniu hokejowym AI {player_name}, czas pokazać swoje umiejętności!",
    "Pokaż na co cię stać {player_name}!",
    "Czas start {player_name}! Pokaż swoje umiejętności hokejowe!"
]

german_welcome_messages = [
    "Hallo {player_name}, willkommen zur AI Hockey Challenge. Fangen wir an!",
    "Willkommen zur AI Hockey Challenge {player_name}, Zeit deine Fähigkeiten zu zeigen!",
    "Zeig uns was du drauf hast {player_name}!",
    "Es geht los {player_name}! Zeig uns deine Hockey-Fähigkeiten!"
]

spanish_welcome_messages = [
    "Hola {player_name}, bienvenido al desafío de hockey de IA. ¡Empecemos!",
    "Bienvenido al desafío de hockey de IA {player_name}, ¡hora de mostrar tus habilidades!",
    "Demuestra lo que tienes {player_name}!",
    "¡Es hora {player_name}! ¡Demuestra tus habilidades de hockey!"
]

english_welcome_messages = [
    "Hi {player_name}, welcome to the AI hockey challenge. Let's get started!", 
    "Welcome to the AI hockey challenge {player_name}, time to show us your skills!", 
    "Show us what you've got {player_name}!",
    "It's go time {player_name}! Show us your hockey skills!"
]

# Pre-attempt messages
swedish_pre_attempt_messages = [
    "Okej {player_name}, för försök {attempt_no}, sikta på den {target} sidan av målet. Lycka till!", 
    "Redo {player_name}? Sikta på den {target} sidan av målet. Nu kör vi!", 
    "Nu kör vi {player_name}! På försök {attempt_no}, sikta på den {target} sidan av målet. Du fixar det!",
    "På försök {attempt_no}, kommer du att sikta på {target}. Lycka till!"
]

norwegian_pre_attempt_messages = [
    "Okay {player_name}, for forsøk {attempt_no}, sikt på den {target} siden av målet. Lykke til!", 
    "Klar {player_name}? Sikt på den {target} siden av målet. Nå kjører vi!", 
    "Nå er det dags {player_name}! På forsøk {attempt_no}, sikt på den {target} siden av målet. Du klarer det!",
    "På forsøk {attempt_no}, skal du sikte på {target}. Lykke til!"
]

danish_pre_attempt_messages = [
    "Okay {player_name}, for forsøg {attempt_no}, sigt efter den {target} side af målet. Held og lykke!", 
    "Klar {player_name}? Sigt efter den {target} side af målet. Nu kører vi!", 
    "Nu er det tid {player_name}! På forsøg {attempt_no}, sigt efter den {target} side af målet. Du klarer det!",
    "På forsøg {attempt_no}, vil du sigte efter {target}. Held og lykke!"
]

polish_pre_attempt_messages = [
    "Okej {player_name}, przy próbie {attempt_no}, celuj w {target} część bramki. Powodzenia!",
    "Gotowy {player_name}? Celuj w {target} część bramki. Do dzieła!",
    "Czas na strzał {player_name}! Przy próbie {attempt_no}, celuj w {target} część bramki. Dasz radę!",
    "Przy próbie {attempt_no}, będziesz celować w {target} część bramki. Powodzenia!"
]

german_pre_attempt_messages = [
    "Okay {player_name}, für Versuch {attempt_no}, ziele auf die Ecke {target} des Tors. Viel Glück!",
    "Bereit {player_name}? Ziele auf die Ecke {target} des Tors. Packen wir es an!",
    "Los geht's {player_name}! Bei Versuch {attempt_no}, ziele auf die Ecke {target} des Tors. Du schaffst das!",
    "Bei Versuch {attempt_no}, zielst du auf {target}. Viel Erfolg!"
]

spanish_pre_attempt_messages = [
    "Bien {player_name}, para el intento {attempt_no}, apunta al lado {target} de la portería. ¡Buena suerte!",
    "¿Listo {player_name}? Apunta al lado {target} de la portería. ¡Vamos a hacerlo!",
    "¡Es hora {player_name}! En el intento {attempt_no}, apunta al lado {target} de la portería. ¡Tú puedes!",
    "En el intento {attempt_no}, estarás apuntando {target}. ¡Mucha suerte!"
]

english_pre_attempt_messages = [
    "Okay {player_name}, for attempt {attempt_no}, aim for the {target} side of the net. Good luck!", 
    "Ready {player_name}? Aim for the {target} side of the net. Let's do this!", 
    "Go time {player_name}! On attempt {attempt_no}, aim for the {target} side of the net. You got this!",
    "On attempt {attempt_no}, you'll be aiming for the {target}. Best of luck!"
]

# Outro messages
swedish_outro_messages = [
    "Bra jobbat {player_name}, gå och prata med en tränare för att höra din analys!",
    "Tack för att du var med {player_name}, gå och prata med en tränare för att höra din analys!",
    "Snyggt jobbat {player_name}, gå och prata med en tränare för att höra din analys!"
]

danish_outro_messages = [
    "Godt gået {player_name}, gå hen og snak med en træner for at høre din analyse!",
    "Tak fordi du deltog {player_name}, gå hen og snak med en træner for at høre din analyse!",
    "Godt arbete {player_name}, gå hen og snak med en træner for at høre din analyse!"
]

norwegian_outro_messages = [
    "Bra jobba {player_name}, gå og snakk med en trener for å høre din analyse!",
    "Takk for at du deltok {player_name}, gå og snakk med en trener for å høre din analyse!",
    "Bra jobba {player_name}, gå og snakk med en trener for å høre din analyse!"
]

polish_outro_messages = [
    "Dobra robota {player_name}, idź do trenera, aby usłyszeć swoją analizę!",
    "Dzięki za udział {player_name}, idź do trenera, aby usłyszeć swoją analizę!",
    "Świetna robota {player_name}, idź do trenera, aby usłyszeć swoją analizę!"
]

german_outro_messages = [
    "Gute Arbeit {player_name}, geh zu einem Trainer, um deine Analyse zu hören!",
    "Danke fürs Mitmachen {player_name}, geh zu einem Trainer, um deine Analyse zu hören!",
    "Toller Job {player_name}, geh zu einem Trainer, um deine Analyse zu hören!"
]

spanish_outro_messages = [
    "¡Buen trabajo {player_name}, ve con un entrenador para escuchar tu análisis!",
    "¡Gracias por participar {player_name}, ve con un entrenador para escuchar tu análisis!",
    "¡Excelente trabajo {player_name}, ve con un entrenador para escuchar tu análisis!"
]

english_outro_messages = [
    "Solid effort {player_name}, go find a coach to hear your analysis!",
    "Thanks for taking part {player_name}, go find a coach to hear your analysis!",
    "Nice job {player_name}, go find a coach to hear your analysis!"
]
