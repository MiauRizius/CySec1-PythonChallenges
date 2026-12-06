from itertools import cycle

def vigenere_encrypt(message: str, key: str) -> str:
    cipher = ""
    for k, v in zip(message, cycle(key)):
        cipher += idx_char((char_idx(k) + char_idx(v)) % 26)
    return cipher

def char_idx(c: str) -> int:
    return ord(c)-97

def idx_char(idx: int) -> str:
    return chr(idx+97)

def main() -> None:
    assert vigenere_encrypt("etinciduntsitlaboretemporaporromodiest",
                            "rybqmrcmdwxatvfhezkugmwthtekzbjntgbko") == "vrjdozfgqppimgfisqonkylhyttyqsxzhjjogk"
    assert vigenere_encrypt("quisquamquaeratdolorsitdolorem",
                            "aijjoogfnaoxtfzbbzsufqly") == "qcrbeigrduobkfsepkglxyebotxasa"
    assert vigenere_encrypt("aliquamdoloremsedipsumvelitnumquamdoloremipsum",
                            "ehqqpklymmueljzqaudlhvyswjmae") == "esygjkxbaxivpvrudcsdbhtwhrfnyqxkqbnzjadyqtyrkm"
    assert vigenere_encrypt("laboreconsecteturaliquamporrosedest",
                            "bqoxeaqzfgqvqenrqeesfnvjvbmzc") == "mqplvesnsyuxjiglhepavhvvkpdqqturbwt"
    assert vigenere_encrypt("temporaametdoloremmagnam", "jlc") == "cpoyztjlonefxwqapovliwlo"
    assert vigenere_encrypt("quiquiaeiusnondolornumquam", "hacfhbgkupajve") == "xukvbjgocjswjrkontyoawkjav"
    assert vigenere_encrypt("sitnequedoloretinciduntest", "qzqyidolfxyycknkzfciwhwvs") == "ihjlmtipiljmtogsmhklqupzkj"
    assert vigenere_encrypt("consecteturquisquamnonestporrolaborealiquamnumquam",
                            "fmwozisyxndzpyzbjblvuecuspzg") == "hajgdklcqhupjgrrdbxiirgmlenxwahoawjcxylpjylodnbpuq"
    assert vigenere_encrypt("dolormagnamlaborealiquamconsectetur", "d") == "grorupdjqdpoderuhdoltxdpfrqvhfwhwxu"
    assert vigenere_encrypt("dolorequiquianumquamporro", "ol") == "rzzzfpefwbitoyixefoxdzfcc"
    assert vigenere_encrypt("sitututsedadipiscinumquamvelit",
                            "ffzbbyudvluiwxbwkhjhtjwxnblona") == "xnsvusnvzoulemjompwbfzqxzwpzvt"
    assert vigenere_encrypt("modiametquisquamipsumut", "qkvxbwyszeew") == "cyyfbiclpymogevjjlqmlyx"
    assert vigenere_encrypt("sedipsumquaeratmagnammodi", "nyibjvmoei") == "fcljyngaucnczbchmurizkwer"
    assert vigenere_encrypt("aliquammagnamdoloremvelitporrositeiusadipisci",
                            "bvhfvjjzklcbrndevokknzvuoobcvx") == "bgpvpjvlkrpbdqrpjfowidgchdptmltdajddbzntrjjpl"
    assert vigenere_encrypt("ametmagnamsitmagnamsitdolor", "ctaerqygrmirvcmx") == "cfexdqetryazoomdptmwzjbucaz"
    assert vigenere_encrypt("voluptatemquiquianonmodi", "wutbesofoo") == "rievtloysamobryaoscbiiwj"
    assert vigenere_encrypt("modiporroestsedut", "wkjao") == "iymidkbaosodberqd"
    assert vigenere_encrypt("aliquamipsumadipiscidoloreestaliquamut",
                            "onulvvjgigwubwqxeuilejmpvgurjunk") == "oycbpvvoxyqgbzymmmkthxxdmkyjcuysehuxpo"
    assert vigenere_encrypt("ametametsitipsum", "ebffccrjdftu") == "enjycovcvnmcttzr"
    assert vigenere_encrypt("velitametquiquiadoloremvoluptatemutnon",
                            "lpnkrja") == "gtyskjmpidezzutpqycxrpbiycdpepgoddtyda"

if __name__ == '__main__':
    main()