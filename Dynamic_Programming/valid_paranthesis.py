valid_paranthesis = []
def generate_paranthesis(n,para,open,close):
    print(para)
    if open+close == n:
        # this is the valid paranthesis
        valid_paranthesis.append("".join(para))
        return
    # check that it is opening then insert the open paranthesi
    if open < n//2:
        para.append("(")
        generate_paranthesis(n,para,open+1,close)
        para.pop()

    if open > close:
        # two option add the opening paranthesis or not
        # adding the opening paranthesis
    
        para.append(")")
        generate_paranthesis(n,para, open,close+1)
        para.pop()

if __name__ == "__main__":
    n = 4
    generate_paranthesis(n,[],0,0)
    print(valid_paranthesis)
    