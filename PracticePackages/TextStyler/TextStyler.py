class TextStyler:
    """Class That styles text
    """
    def __init__(self, text):
        """Initializes the text

        Args:
            text (str): The text that the user wants to style
        """
        self.text = text

    def bold(self):
        """Bolds the text

        Returns:
            result: Returns the result of the bold
        """
        result = ''
        for c in self.text:
            if 'A' <= c <= 'Z':
                result += chr(0x1D400 + ord(c) - ord('A'))
            elif 'a' <= c <= 'z':
                result += chr(0x1D434 + ord(c) - ord('a'))
            else:
                result += c
        return result

    def strike(self):
        result = ''
        for c in self.text:
            result = result + c + '\u0336'
        return result

    def italic(self):
        result = ''
        for c in self.text:
            if 'A' <= c <= 'Z':
                result += chr(0x1D434 + ord(c) - ord('A'))
            elif 'a' <= c <= 'z':
                result += chr(0x1D468 + ord(c) - ord('a'))
            else:
                result += c
        return result

    def underline(self):
        result = ''
        for c in self.text:
            result = result + c + '\u0332'
        return result

    def bubble_text(self):
        result = ''
        for c in self.text:
            if 'A' <= c <= 'Z':
                result += chr(0x1D552 + ord(c) - ord('A'))  # Use the same range as lowercase letters
            elif 'a' <= c <= 'z':
                result += chr(0x1D552 + ord(c) - ord('a'))
            elif '0' <= c <= '9':
                result += chr(0x1D7D8 + ord(c) - ord('0'))
            elif c == ' ':
                result += ' '
            else:
                result += c
        return result

    def small_caps(self):
        small_caps_mapping = str.maketrans(
            'abcdefghijklmnopqrstuvwxyz',
            'ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘoʀꜱᴛᴜᴠᴡxʏᴢ'
        )
        return self.text.translate(small_caps_mapping)

    def fraktur(self):
        fraktur_mapping = str.maketrans(
            'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ',
            '𝖆𝖇𝖈𝖉𝖊𝖋𝖌𝖍𝖎𝖏𝖐𝖑𝖒𝖓𝖔𝖕𝖖𝖗𝖘𝖙𝖚𝖛𝖜𝖝𝖞𝖟𝕬𝕭𝕮𝕯𝕰𝕱𝕲𝕳𝕴𝕵𝕶𝕷𝕸𝕹𝕺𝕻𝕼𝕽𝕾𝕿𝖀𝖁𝖂𝖃𝖄𝖅'
        )
        return self.text.translate(fraktur_mapping)

    def double_struck(self):
        double_struck_mapping = str.maketrans(
            'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ',
            '𝕒𝕓𝕔𝕕𝕖𝕗𝕘𝕙𝕚𝕛𝕜𝕝𝕞𝕟𝕠𝕡𝕢𝕣𝕤𝕥𝕦𝕧𝕨𝕩𝕪𝕫𝔸𝔹ℂ𝔻𝔼𝔽𝔾ℍ𝕀𝕁𝕂𝕃𝕄ℕ𝕆ℙℚℝ𝕊𝕋𝕌𝕍𝕎𝕏𝕐ℤ'
        )
        return self.text.translate(double_struck_mapping)
    
    def monospace(self):
        result = ''
        for c in self.text:
            if 'A' <= c <= 'Z':
                result += chr(0x1D670 + ord(c) - ord('A'))
            elif 'a' <= c <= 'z':
                result += chr(0x1D68A + ord(c) - ord('a'))
            elif '0' <= c <= '9':
                result += chr(0x1D7F6 + ord(c) - ord('0'))
            else:
                result += c
        return result
    
    def upside_down(self):
        upside_down_mapping = str.maketrans(
            'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789',
            'ɐqɔpǝɟƃɥᴉɾʞlɯuodbɹsʇnʌʍxʎz∀qƆpƎℲפHIſʞ˥WNOԀQᴚS┴∩ΛMX⅄Z0ƖᄅƐㄣϛ9ㄥ86'
        )
        return self.text.translate(upside_down_mapping)
    
    def script(self):
        script_mapping = str.maketrans(
            'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ',
            '𝒶𝒷𝒸𝒹𝑒𝒻𝑔𝒽𝒾𝒿𝓀𝓁𝓂𝓃𝑜𝓅𝓆𝓇𝓈𝓉𝓊𝓋𝓌𝓍𝓎𝓏𝒜𝐵𝒞𝒟𝐸𝐹𝒢𝐻𝐼𝒥𝒦𝐿𝑀𝒩𝒪𝒫𝒬𝑅𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵'
        )
        return self.text.translate(script_mapping)

    def circled(self):
        circled_mapping = str.maketrans(
            'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789',
            'ⓐⓑⓒⓓⓔⓕⓖⓗⓘⓙⓚⓛⓜⓝⓞⓟⓠⓡⓢⓣⓤⓥⓦⓧⓨⓩⒶⒷⒸⒹⒺⒻⒼⒽⒾⒿⓀⓁⓂⓃⓄⓅⓆⓇⓈⓉⓊⓋⓌⓍⓎⓏ⓪①②③④⑤⑥⑦⑧⑨'
        )
        return self.text.translate(circled_mapping)

    def squared(self):
        squared_mapping = str.maketrans(
            'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789',
            '🄰🄱🄲🄳🄴🄵🄶🄷🄸🄹🄺🄻🄼🄽🄾🄿🅀🅁🅂🅃🅄🅅🅆🅇🅈🅉🅰🅱🅲🅳🅴🅵🅶🅷🅸🅹🅺🅻🅼🅽🅾🅿🆀🆁🆂🆃🆄🆅🆆🆇🆈🆉0123456789'
        )
        return self.text.translate(squared_mapping)

    def sans_serif(self):
        result = ''
        for c in self.text:
            if 'A' <= c <= 'Z':
                result += chr(0x1D5A0 + ord(c) - ord('A'))
            elif 'a' <= c <= 'z':
                result += chr(0x1D5BA + ord(c) - ord('a'))
            else:
                result += c
        return result

    def sans_serif_bold(self):
        result = ''
        for c in self.text:
            if 'A' <= c <= 'Z':
                result += chr(0x1D5D4 + ord(c) - ord('A'))
            elif 'a' <= c <= 'z':
                result += chr(0x1D5EE + ord(c) - ord('a'))
            else:
                result += c
        return result

    def sans_serif_italic(self):
        result = ''
        for c in self.text:
            if 'A' <= c <= 'Z':
                result += chr(0x1D608 + ord(c) - ord('A'))
            elif 'a' <= c <= 'z':
                result += chr(0x1D622 + ord(c) - ord('a'))
            else:
                result += c
        return result

    def sans_serif_bold_italic(self):
        result = ''
        for c in self.text:
            if 'A' <= c <= 'Z':
                result += chr(0x1D63C + ord(c) - ord('A'))
            elif 'a' <= c <= 'z':
                result += chr(0x1D656 + ord(c) - ord('a'))
            else:
                result += c
        return result

    def leet_speak(self):
        leet_mapping = str.maketrans(
            'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890 !@#$%^&*()',
            '48cd3f6h1jklmn0pqr57uvwx2z48CD3F6H1JKLMN0PQR57UVWX2Z1234567890 !@#$%^&*()'
        )
        return self.text.translate(leet_mapping)
    
    def fullwidth(self):
        fullwidth_mapping = str.maketrans(
            '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ',
            '０１２３４５６７８９ａｂｃｄｅｆｇｈｉｊｋｌｍｎｏｐｑｒｓｔｕｖｗｘｙｚＡＢＣＤＥＦＧＨＩＪＫＬＭＮＯＰＱＲＳＴＵＶＷＸＹＺ'
        )
        return self.text.translate(fullwidth_mapping)

    def binary(self):
        return ' '.join(format(ord(c), '08b') for c in self.text)
    
    def number_to_roman(self):
        val = [
            1000, 900, 500, 400,
            100, 90, 50, 40,
            10, 9, 5, 4,
            1
        ]
        syb = [
            "M", "CM", "D", "CD",
            "C", "XC", "L", "XL",
            "X", "IX", "V", "IV",
            "I"
        ]
        roman_num = ''
        i = 0
        num = int(self.text)
        while  num > 0:
            for _ in range(num // val[i]):
                roman_num += syb[i]
                num -= val[i]
            i += 1
        return roman_num

    def number_to_hex(self):
        return hex(int(self.text))

    def number_to_oct(self):
        return oct(int(self.text))

    def number_to_bin(self):
        return bin(int(self.text))
    
    def morse_code(self):
        morse_code_mapping = {
            'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.', 
            'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..', 
            'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.', 
            'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 
            'Y': '-.--', 'Z': '--..', ' ': ' / ', '0': '-----', '1': '.----', 
            '2': '..---', '3': '...--', '4': '....-', '5': '.....', '6': '-....', 
            '7': '--...', '8': '---..', '9': '----.'
        }
        return ' '.join(morse_code_mapping[c.upper()] for c in self.text.upper())

    def reverse(self):
        return self.text[::-1]
    
    def saikiK(self):
        return self.text.replace("Saiki K", "Ψ Saiki K Ψ")
    
    def surroundSaikiK(self):
        return "Ψ " + self.text + " Ψ"

    def shuffle(self):
        words = self.text.split()
        result = ' '.join(word[0] + ''.join(random.sample(word[1:-1], len(word) - 2)) + word[-1] if len(word) > 2 else word for word in words)
        return result

    def alternating_case(self):
        return ''.join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(self.text))

    def title_case(self):
        return self.text.title()

    def camel_case(self):
        return ''.join(word.capitalize() for word in self.text.split())

    def snake_case(self):
        return '_'.join(word.lower() for word in self.text.split())

    def kebab_case(self):
        return '-'.join(word.lower() for word in self.text.split())

    

    
    


    

"""
styler = TextStyler("hello world, HELLO WORLD")
print(styler.bold())
print(styler.strike())
print(styler.italic())
print(styler.underline())
print(styler.bubble_text())
print(styler.small_caps())
print(styler.fraktur())
print(styler.double_struck())
print(styler.monospace())
print(styler.upside_down())
print(styler.script())
print(styler.circled())
print(styler.squared())
print(styler.sans_serif())
print(styler.sans_serif_bold())
print(styler.sans_serif_italic())
print(styler.sans_serif_bold_italic())
print(styler.leet_speak())

print("-----------------------------")

print("Hello", TextStyler("Hello World").bold())
print("Hello", TextStyler("Hello World").bubble_text())
print("Hello", TextStyler("Hello World").small_caps())
print("Hello", TextStyler("Hello World").fraktur())
print("Hello", TextStyler("Hello World").double_struck())
print("Hello", TextStyler("Hello World").monospace())
print("Hello", TextStyler("Hello World").upside_down())
print("Hello", TextStyler("Hello World").script())
print("Hello", TextStyler("Hello World").circled())
print("Hello", TextStyler("Hello World").squared())
print("Hello", TextStyler("Hello World").sans_serif())
print("Hello", TextStyler("Hello World").sans_serif_bold())
print("Hello", TextStyler("Hello World").sans_serif_italic())
print("Hello", TextStyler("Hello World").sans_serif_bold_italic())
print("Hello", TextStyler("Hello World").leet_speak())
print("Hello", TextStyler("11").number_to_roman())
print("Hello", TextStyler("11").number_to_hex())
print("Hello", TextStyler("11").number_to_oct())
print("Hello", TextStyler("11").number_to_bin())
print("Hello", TextStyler(TextStyler("Saiki K is the best").saikiK()).surroundSaikiK())
print("Hello", TextStyler("Saiki K is the best").surroundSaikiK())
print("Hello", TextStyler("Saiki K is the best").saikiK())
"""