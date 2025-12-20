def mod_inverse(a, m):
    return pow(a, -1, m)

def point_add(P, Q, a, p):
    if P is None:
        return Q
    if Q is None:
        return P

    x1, y1 = P
    x2, y2 = Q

    if x1 == x2 and (y1 != y2 or y1 == 0):
        return None

    if P == Q:
        numerator = (3 * x1**2 + a) % p
        denominator = (2 * y1) % p
    else:
        numerator = (y2 - y1) % p
        denominator = (x2 - x1) % p

    try:
        inv_denom = mod_inverse(denominator, p)
    except ValueError:
        return None
        
    lam = (numerator * inv_denom) % p

    x3 = (lam**2 - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p

    return (x3, y3)

a = 1
b = 6
p = 11
G = (2, 7)

print(f"Curve: y^2 = x^3 + {a}x + {b} mod {p}")
print(f"Generator G: {G}")
print("-" * 30)

current_point = G
print(f"1G  = {current_point}")

for k in range(2, 14):
    current_point = point_add(current_point, G, a, p)
    
    display = "O (Infinity)" if current_point is None else str(current_point)
    print(f"{k:<2}G = {display}")

def find_elliptic_curve_points(a, b, p):
    """
    Finds all integer points (x, y) on the curve y^2 = x^3 + ax + b mod p.
    """
    points = []
    
    print(f"Finding points for curve: y^2 = x^3 + {a}x + {b} mod {p}")
    print(f"{'x':<5} | {'RHS (x^3+x+6)':<15} | {'Quadratic Residue?':<18} | {'Valid y'}")
    print("-" * 65)

    for x in range(p):
        rhs = (x**3 + a*x + b) % p
        
        valid_y = []
        for y in range(p):
            if (y**2) % p == rhs:
                valid_y.append(y)
        
        is_qr = "Yes" if valid_y else "No"
        y_str = str(valid_y) if valid_y else "-"
        print(f"{x:<5} | {rhs:<15} | {is_qr:<18} | {y_str}")

        for y in valid_y:
            points.append((x, y))
            
    return points

a = 1
b = 6
p = 11

found_points = find_elliptic_curve_points(a, b, p)

print("-" * 65)
print(f"Total finite points found: {len(found_points)}")
print("List of points (excluding Infinity):")
print(sorted(found_points))
