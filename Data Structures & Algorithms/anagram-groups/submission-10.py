class Solution:
    def groupAnagrams(self, strs):
      hash = {}
      resulta = []
      space  = 0
      for word in strs : 
         w = sorted(word)
         w = "".join(w)
         if (w.strip() == "") : 
             space+=1
             continue
        
         if w in hash : 
           hash[w] = [*hash[w] , word]
         else : 
           hash[w] = [word]
      
      for key , value in hash.items() : 
          resulta.append(value)
      if space != 0 : 
         resulta  = [[""]*space , *resulta]
      return resulta


