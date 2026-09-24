class Solution {
public:
    string encode(vector<string>& strs) {
        string temp = "";
        int j;

        for (int i = 0; i < strs.size(); i++){
            temp += to_string(strs[i].size()) + "#" + strs[i];
        }

        return temp;
    }


    vector<string> decode(string s) {
        vector<string> str;
        int i = 0;

        while (i < s.size()){
            // manually parse the length, digit by digit, until '#'
            int count_letters = 0;
            while (s[i] != '#'){
                count_letters = count_letters * 10 + (s[i] - '0');
                i += 1;
            }
            i += 1; // skip the '#' itself

            string word = "";   // reset for every string

            for (int j = 0; j < count_letters; j++){
                word += s[i + j];
            }
            
            str.push_back(word);

            i += count_letters; // jump past this string's content
        }

        return str;
    }
};
