class ThreatClassifier:
    
    # Define dangerous classes (Real & Simulated)
    REAL_WEAPONS = ['weapon', 'gun', 'pistol', 'rifle', 'knife', 'sword', 'machete', 'scissors', 'baseball bat', 'chainsaw']
    SIMULATED_WEAPONS = ['cell phone', 'remote', 'umbrella'] # Proxies for testing
    
    SUSPICIOUS_ITEMS = ['backpack', 'suitcase', 'handbag'] # Unattended bags
    
    @staticmethod
    def classify(detections):
        """
        Analyze detections and return a threat level.
        Output: 'NORMAL', 'SUSPICIOUS', 'CRITICAL'
        """
        threat_level = 'NORMAL'
        details = []
        
        # Counts
        person_count = 0
        weapon_detected = False
        
        for det in detections:
            obj_class = det['class'].lower()
            
            if obj_class == 'person':
                person_count += 1
            
            # Check Real Weapons
            if obj_class in ThreatClassifier.REAL_WEAPONS:
                threat_level = 'CRITICAL'
                weapon_detected = True
                details.append(f"WEAPON DETECTED: {obj_class}")
            
            # Check Simulated Weapons (For Testing)
            elif obj_class in ThreatClassifier.SIMULATED_WEAPONS:
                if threat_level != 'CRITICAL':
                    threat_level = 'SUSPICIOUS' # Flag as suspicious for sim
                    details.append(f"Simulated Weapon/Device: {obj_class}")

            # Check Suspicious Items
            elif obj_class in ThreatClassifier.SUSPICIOUS_ITEMS:
                 if threat_level == 'NORMAL':
                     threat_level = 'SUSPICIOUS'
                     details.append(f"Suspicious Item: {obj_class}")

        # Contextual Analysis
        
        # 1. Armed Person (Implied by presence of both, though not strict association without ID tracking)
        if person_count > 0 and weapon_detected:
             if "Armed Person" not in details:
                 details.append("Potential Armed Person detected")
        
        # 2. Crowd Detection / Fight Potential
        if person_count >= 4:
            if threat_level != 'CRITICAL':
                threat_level = 'SUSPICIOUS'
            details.append(f"Crowd Detected ({person_count} people) - Monitor for activity")

        # 3. Solitary Suspicious Item (Bag without person? Hard to tell snapshot-only, but flag it)
        
        if not details:
            details.append("Routine Monitoring")
            
        return threat_level, ", ".join(details)
