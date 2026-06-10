from app.models.person import Person

class Owner(Person):
    def __init__(
        self,
        owner_id,
        name,
        phone
    ):

        super().__init__(
            owner_id,
            name,
            phone
        )

    def to_dict(self):

        return {
            "owner_id":
                self.person_id,
            "name":
                self.name,
            "phone":
                self.phone
        }
