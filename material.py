class Material:
    def __init__(self, name, restitution=0.8, friction=0.98):
        self.name = name
        self.restitution = restitution
        self.friction = friction

    def __repr__(self):
        return f"Material({self.name}, restitution={self.restitution}, friction={self.friction})"

steel = Material("steel", restitution=0.9, friction=0.6)
rubber = Material("rubber", restitution=0.8, friction=0.9)
wood = Material("wood", restitution=0.7, friction=0.7)
default_material = Material("default", restitution=0.8, friction=0.98)