class bank:

    bank_name = str

    person_name = str

    account_num = int

    balance = int

    def set_customer_details(self,person_name,account_num,balance ):

        self.bank_name ="SBI"

        self.person_name = person_name
        
        self.account_num = account_num

        self.balance = balance

    def bank_enq(self):

        print(self.bank_name,self.person_name,self.account_num,self.balance)


tiya_instance = bank()

tiya_instance.set_bank("SBI","tiya",1234566,123689)

tiya_instance.display_bank()