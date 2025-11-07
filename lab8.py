# Function 1: Check if a Matrix is a Magic Square
# This function checks if a given N x N matrix is a magic square.
def read_fasta(file_path):

    with open(file_path) as f:
     lines = f.readlines()
     header = lines[0].strip() #remove extra spaces/newlines in the header
    sequence = ''.join(line.strip() for line in lines[1:])  #join all sequence lines
    return header, sequence
header, dna_seq = read_fasta(r"c:\Users\Mo\Downloads\sequence.fasta")

print(header)
print(dna_seq[:100])  # print first 100 bases




# Function 2: Generate a Magic Square for an Odd Integer n
# This function generates an N x N magic square for an odd integer n.
def base_percentages(seq):
   
   seq = seq.upper()  #convert to uppercase to avoid case mismatch
   
   return {b: seq.count(b)/len(seq)*100 for b in 'ATGC'}

#Test the function 
print(base_percentages('ATGCATGC'))  #the sequence 'ATGCATGC' has 25% of each base
 