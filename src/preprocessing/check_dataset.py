import json

# correct file path
path = r"D:\WPI\NLP\Released-Microsoft-dataset-main\train.txt"

# load entire JSON array
with open(path, "r", encoding="utf-8") as f:
    data = json.load(f)

print("Total papers:", len(data))
print("-" * 80)

# Print first 3 papers (summary)
for i in range(3):
    paper = data[i]
    print("ID:", paper["publication_ID"])
    print("Title:", paper["title"])
    print("Abstract:", paper["abstract"][:200], "...")
    print("Citations:", paper["Citations"])
    print("Authors:", len(paper["authors"]))
    print("-" * 80)
