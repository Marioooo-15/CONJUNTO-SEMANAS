def is_graphical_sequence(degrees):
    """
    Valida si una secuencia de grados es gráfica usando Havel-Hakimi.
    """
    if not degrees:
        return True
    
    # Copia y ordena descendente
    seq = sorted(degrees, reverse=True)
    
    if sum(seq) % 2 != 0:
        return False
        
    while seq:
        d1 = seq.pop(0)
        
        if d1 == 0:
            return True
            
        if d1 > len(seq):
            return False
            
        # Restar 1 a los siguientes d1 elementos
        for i in range(d1):
            seq[i] -= 1
            if seq[i] < 0:
                return False
        
        # Reordenar
        seq.sort(reverse=True)
        
    return True

if __name__ == "__main__":
    print("=== Validación Havel-Hakimi (Python) ===")
    test_cases = [
        ([4, 3, 3, 2, 2, 2, 1, 1], True),
        ([3, 2, 2, 1], True),
        ([3, 3, 3, 1], False),
        ([5, 5, 4, 3, 2, 1], False),
        ([3, 3, 3, 3], True)
    ]
    
    for seq, expected in test_cases:
        result = is_graphical_sequence(seq)
        status = "PASS" if result == expected else "FAIL"
        print(f"Secuencia: {seq} -> {result} (Esperado: {expected}) [{status}]")
