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

ascii_art = "\n".join(ascii_art_lines)

import re

def computePolkadotScore(ascii_art_text: str) -> int:
    lines = ascii_art_text.splitlines()
    
    # 1. Dynamically find pupils (the two dots '•' on her face)
    num_pupil_chars = 2
    for line in lines:
        if "•" in line and ";" in line:
            num_pupil_chars = line.count("•")
            break

    # 2. Dynamically find the Lips Line and use the rules to establish bounds
    # Rules say lips cannot contain spaces, hyphens, commas, or quotes.
    lips_start_x = None
    lips_end_x = None
    
    for line in lines:
        if '"""";' in line:
            # Strip out the forbidden characters to find the valid lip markers (the semicolons)
            # We track their original index positions in the line
            valid_lip_indices = [i for i, char in enumerate(line) if char == ';']
            if len(valid_lip_indices) >= 2:
                lips_start_x = valid_lip_indices[0]
                lips_end_x = valid_lip_indices[-1]
                break

    # 3. Dynamically count the dress polkadots based on the calculated boundaries
    inside_count = 0
    outside_count = 0
    
    for line in lines:
        # Standardize the line so both 'O' and '0' are treated the same way
        normalized_line = line.replace('0', 'O')
        
        # Isolate rows that are part of her dress layout matrix
        if 'O' in normalized_line and ('-' in normalized_line or ';' in normalized_line or ',' in normalized_line):
            for x, char in enumerate(normalized_line):
                if char == 'O':
                    # Ignore trailing metadata / watermarks on the far right
                    if x > 50:
                        continue
                    
                    # Check if the polkadot falls inside or outside the lip column bounds
                    if lips_start_x <= x <= lips_end_x:
                        inside_count += 1
                    else:
                        outside_count += 1

    # Apply the official formula: Outside + (Inside * Pupils)
    return outside_count + (inside_count * num_pupil_chars)

if __name__ == "__main__":
    score = computePolkadotScore(ascii_art)
    print(f"FINAL SCORE   : {score}")