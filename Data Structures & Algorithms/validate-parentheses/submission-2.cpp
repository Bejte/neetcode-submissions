class Solution {
public:
    bool isValid(string s) {
        stack<char> p;

        for (char c : s)
        {
            if(p.empty())
            {
                p.push(c);
            }
            else if (p.top() == '(' && c == ')')
            {
                p.pop();
            }
            else if (p.top() == '[' && c == ']')
            {
                p.pop();
            }
            else if (p.top() == '{' && c == '}')
            {
                p.pop();
            }
            else
            {
                p.push(c);
            }
        }

        return p.empty();
    }
};
