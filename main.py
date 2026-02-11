# ======================================
# Simple Elliptic Curve Diffie Hellman
# FULL WORKING VERSION (BEGINNER)
# ======================================


class ECC:
    def __init__(self, a, b, p):
        self.a = a
        self.b = b
        self.p = p

    # modular inverse (safe)
    def inv(self, n):
        n = n % self.p
        if n == 0:
            return None
        return pow(n, -1, self.p)

    # point addition
    def add(self, P, Q):
        if P is None:
            return Q
        if Q is None:
            return P

        x1, y1 = P
        x2, y2 = Q

        if x1 == x2 and (y1 + y2) % self.p == 0:
            return None

        if P != Q:
            inv = self.inv(x2 - x1)
            if inv is None:
                return None
            m = ((y2 - y1) * inv) % self.p
        else:
            inv = self.inv(2 * y1)
            if inv is None:
                return None
            m = ((3 * x1 * x1 + self.a) * inv) % self.p

        x3 = (m * m - x1 - x2) % self.p
        y3 = (m * (x1 - x3) - y1) % self.p

        return (x3, y3)

    # point multiplication
    def multiply(self, k, P):
        result = None
        temp = P

        while k > 0:
            if k % 2 == 1:
                result = self.add(result, temp)
            temp = self.add(temp, temp)
            k //= 2

        return result


# ======================================
# MAIN PROGRAM
# ======================================

print("Program Started\n")

# Step A – curve values
a = 2
b = 3
p = 97

curve = ECC(a, b, p)

# Step B – base point
G = (3, 6)
print("Base Point G:", G)


# Step C – Tim keys
tim_private = 5
tim_public = curve.multiply(tim_private, G)


# Step D – Stephen keys
stephen_private = 7
stephen_public = curve.multiply(stephen_private, G)


# Step E – shared secret
tim_shared = curve.multiply(tim_private, stephen_public)
stephen_shared = curve.multiply(stephen_private, tim_public)


# Step F – display
print("\nTim Private Key:", tim_private)
print("Tim Public Key :", tim_public)

print("\nStephen Private Key:", stephen_private)
print("Stephen Public Key :", stephen_public)

print("\nTim Shared Key :", tim_shared)
print("Stephen Shared Key :", stephen_shared)

if tim_shared == stephen_shared:
    print("\n✅ Shared keys are SAME")
else:
    print("\n❌ Shared keys are NOT same")
