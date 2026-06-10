from app.models.person import Person

class Tenant(Person):

    def __init__(self,tenant_id, name, phone,email,address):
        super().__init__(
            tenant_id,
            name,
            phone
        )
        self.email = email
        self.address = address

    def to_dict(self):

        return {
            "tenant_id": self._person_id,
            "name": self._name,
            "phone": self._phone,
            "email": self.email,
            'address': self.address
        }
