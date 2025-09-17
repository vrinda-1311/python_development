class calculator:

    def operations(self,*args,**kwargs):

        if kwargs.get("op")=="+":

            return args[0]+args[1]
        
        if kwargs.get("op")=="-":

            return args[0]-args[1]
        
calculator_insatnce = calculator()

print(calculator_insatnce.operations(10,20,op ="+"))
print(calculator_insatnce.operations(10,20,op ="-"))