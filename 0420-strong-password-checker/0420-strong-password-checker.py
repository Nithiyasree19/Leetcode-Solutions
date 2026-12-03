class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)

        lower = any(c.islower() for c in password)
        upper = any(c.isupper() for c in password)
        digit = any(c.isdigit() for c in password)
        missing = 3 - (lower + upper + digit)

        runs = []
        i = 0

        while i < n:
            j = i
            while j < n and password[j] == password[i]:
                j += 1
            if j - i >= 3:
                runs.append(j - i)
            i = j

        replacements = sum(x // 3 for x in runs)

        if n < 6:
            return max(missing, 6 - n)

        if n <= 20:
            return max(missing, replacements)

        deletions = n - 20

        # First, delete from runs where length % 3 == 0
        for i in range(len(runs)):
            if deletions and runs[i] % 3 == 0:
                runs[i] -= 1
                deletions -= 1
                replacements -= 1

        # Next, delete two characters from runs where length % 3 == 1
        for i in range(len(runs)):
            if deletions >= 2 and runs[i] % 3 == 1:
                runs[i] -= 2
                deletions -= 2
                replacements -= 1

        # Remaining deletions: three deletions reduce one replacement
        replacements -= min(replacements, deletions // 3)

        return (n - 20) + max(missing, replacements)