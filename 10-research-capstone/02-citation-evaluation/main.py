source="The study used 100 samples. The method was tested on dataset A."
rows=[("The study used 100 samples.",0,27),("The method outperformed all baselines.",0,27)]
for quote,start,end in rows:
    print({"claim":quote,"exact_match":source[start:end]==quote})
assert source[:27]=="The study used 100 samples."
print("Human evaluation is still needed for paraphrased and comparative claims.")
