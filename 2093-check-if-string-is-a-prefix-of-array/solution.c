bool isPrefixString(char* s, char** words, int wordsSize) {
    int i = 0;  
    for (int w = 0; w < wordsSize; w++) {
        for (int j = 0; words[w][j] != '\0'; j++) {
            if (s[i] != words[w][j])
                return false;  
            i++;
        }
        if (s[i] == '\0')
            return true;        
    }
    return false;      
    
}
