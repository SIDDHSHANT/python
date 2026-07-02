class mathsmethod:
    count =0
    @classmethod
    def Count(cls):
        cls.count+=1
        print(f"Count is now {cls.count}")

    @staticmethod

    def add(a,b):
        return a+b
    

mathsmethod.Count()

result = mathsmethod.add(100,50)
print(result)