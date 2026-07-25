class Solution:

    def encode(self, strs: List[str]) -> str:
        len_arr = [ str(len(x)) for x in strs ]
        joined_str = ' '.join(strs)
        joined_lens = ' '.join(len_arr)
        return ( str(len(joined_str)) + ' ' + joined_str + ' ' + joined_lens )
    def decode(self, s: str) -> List[str]:
        str_len, _, string = s.partition(' ')
        tbd_str = string[:int(str_len)]
        len_str = string[int(str_len):]
        len_arr = map(int, len_str.split())
        decoded_arr = []
        cum_len = 0
        print(s, str_len)
        for l in len_arr:
            decoded_arr.append(tbd_str[cum_len:cum_len+l])
            cum_len += l + 1
        return decoded_arr
