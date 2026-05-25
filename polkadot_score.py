ascii_art_lines = [
"              ,   ,-',",
"        ,', ,'  ','  ,'   ÅÑGË£ÏÇÄ †(–)Ë ßRÄ†",
"      '-',  '      ,'",
"          ' -,    ',",
"              ' -, ',                                         , - - -,",
"             ('''''' ®'''''''')                        ,,,,,    ,-' -,'''''''',",
"              ` ~„''`„~ '                          ',  ,', -' , -,'' ''''''''',",
"                  \"„  \" - „                   „ - \",®,-'     `~~' ''''''''",
"                 „\"         \" „         „ - \"      ,',,,',",
"               „-\" \" \" \" \" \" \" ~~~~~~\" - „       ,'",
"            „\" –,'' ~ ,       • ; •          \"      \"„",
"            \"\"\"\";      ' - , ,  ; , , , - '' ' ' -,_ ', ',",
"           , -' ' ',           ,'    ,'             ',~', ',",
"         ,'         ' - , ,()' /\\    ',          (),'¯ ,'   `¸`;",
"         ',                            ` ` ` ` ` `      ,-,,,-'",
"           '-,                                  ,¬  ,-'",
"              ' -, ~            ~~~~~~' ' ` ,-'",
"                  `~-,,,,,,,      ,,,,,,,,,,-~'",
"      ('('('(,,,              ;    ;                •Å(V)åö•",
"       '-, '-,'''      ,-';`,`'ˆˆˆˆˆ ,' ;' ' -,           •97•",
"         ;¯ ;      ;  ;  ', ; ; ,'  ;  ‚¸  ' -,        •••",
"         ;   ;     ;       '''''''''''    ``'-,',  ,'",
"         ;   ;, -¬;    O   O   O  O   '-',,,,,,,,,,,,",
"         ;        ;  O   O     O O    O  ,'     O     ,'",
"          ' - - ' `;    O        O  O    O   O    ,'",
"               ,-'   O    O    O  O      O    O   ,'",
"            ,-' O O  O   O        O        O ,'",
"         ,-'   O      O   O   O     O  O     ,'",
"      ,-'  O    O    O  O   O   O O O   O,-'-,",
"       ``¬ -,,,,,,,-¬~,~~~~~~~~~--',)  (' -,",
"                    ',   (',                     ' -,    '-,",
"                     ',)  (',                        `-,)  ' -,",
"                      ',    ',                           `-,  ,',-----,",
"                       ',)   ;                              `\\,- ---'",
"                   ¸,,,,'‡  (;",
"                  (¸,,,,,';_'\\ ßy §(V)òó†(–)775 ™"
]

def computePolkadotScore(art):
    lines = art

    lips_start = -1
    lips_end = -1

    for line in lines:
        import re

        matches = re.finditer(r"~~~~~~'", line)

        for match in matches:
            # Check for a long tilde sequence
            if len(match.group()) >= 5:
                lips_start = match.start()
                lips_end = match.end() - 2
                break

    # Pupils are:
    # ()   ()
    # Total chars used = 4
    pupil_chars = 4

    inside = 0
    outside = 0

    # Count polkadots ('O')
    for line in lines:
        for x, ch in enumerate(line):
            if ch == "O":
                if lips_start <= x <= lips_end:
                    inside += 1
                else:
                    outside += 1
    print(f"OUTSIDE POLKADOTS: {outside}")
    print(f"INSIDE POLKADOTS: {inside}")
    return outside + (inside * pupil_chars)

if __name__ == "__main__":
    score = computePolkadotScore(ascii_art_lines)
    print(f"FINAL SCORE   : {score}")