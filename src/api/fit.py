def fit_percent(required: list[str], nice: list[str], mine: set[str]) -> float:
    total = 0  # რამდენი ქულა ღირს ვაკანსია სულ (მაქსიმუმი)
    got = 0    # რამდენი ქულა მივიღე (რაც მაქვს)

    for item in required:          # აუცილებელი skill-ები
        total += 1                 # ყოველთვის: ეს skill 1 ქულა ღირს
        if item.lower() in mine:   # მაქვს?
            got += 1               #   კი → 1 ქულა ჩემია

    for item in nice:              # სასურველი skill-ები
        total += 0.5               # ყოველთვის: ეს skill 0.5 ქულა ღირს
        if item.lower() in mine:   # მაქვს?
            got += 0.5             #   კი → 0.5 ქულა ჩემია
    
    if total==0:
        return 0
    return got / total * 100       # მივიღე / შეიძლებოდა × 100


def missing(required: list[str], nice: list[str], mine: set[str]) -> list[str]:
    result = []                        # ცარიელი სია: აქ ჩავყრით, რაც მაკლია

    for item in required:              # ჯერ აუცილებელი
        if item.lower() not in mine:   # არ მაქვს?
            result.append(item)        #   კი → სიას ვუმატებთ (≈ JS push)

    for item in nice:                  # მერე სასურველი
        if item.lower() not in mine:
            result.append(item)

    return result

if __name__=="__main__":
    required = ["Python", "Docker", "PostgreSQL"]
    nice = ["Kubernetes"]
    mine = {"docker", "postgresql", "react"}

    print("fit:", fit_percent(required, nice, mine))
    print("missing:", missing(required, nice, mine))
