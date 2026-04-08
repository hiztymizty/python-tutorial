# ============================================
# Level 6 - Challenge 9: Playlist with Magic Methods
# ============================================
# Task:
# Create a Playlist class with:
#   - Attributes: name, songs (list of song title strings)
#   - Magic methods:
#     __str__  -- "Playlist 'name' (X songs)"
#     __repr__ -- "Playlist('name', [songs...])"
#     __len__  -- returns number of songs
#     __eq__   -- two playlists are equal if they have the
#                 same songs (regardless of order)
#     __add__  -- combining two playlists creates a NEW playlist
#                 with all songs from both (no duplicates!)
#     __contains__ -- support "song in playlist" syntax
#
# Also add regular methods:
#     add_song(song), remove_song(song), shuffle()
#
# Test ALL magic methods thoroughly.
# ============================================

# YOUR CODE HERE:


# ============================================
# SOLUTION (try it yourself first!)
# ============================================
#
#
#
#
#
#
#
#
#
#
#
#
#
#

import random


class Playlist:
    def __init__(self, name, songs=None):
        self.name = name
        self.songs = list(songs) if songs else []

    # --- Regular methods ---

    def add_song(self, song):
        if song in self.songs:
            print(f"  '{song}' is already in the playlist!")
        else:
            self.songs.append(song)
            print(f"  Added '{song}' to '{self.name}'")

    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            print(f"  Removed '{song}' from '{self.name}'")
        else:
            print(f"  '{song}' not found in '{self.name}'!")

    def shuffle(self):
        random.shuffle(self.songs)
        print(f"  Shuffled '{self.name}'!")

    def show(self):
        print(f"\n  {self}")
        for i, song in enumerate(self.songs, 1):
            print(f"    {i}. {song}")

    # --- Magic methods ---

    def __str__(self):
        """Human-readable: for print()."""
        return f"Playlist '{self.name}' ({len(self)} songs)"

    def __repr__(self):
        """Developer-friendly: for debugging."""
        return f"Playlist('{self.name}', {self.songs})"

    def __len__(self):
        """Support len(playlist)."""
        return len(self.songs)

    def __eq__(self, other):
        """Two playlists are equal if they have the same songs (any order)."""
        if not isinstance(other, Playlist):
            return False
        return sorted(self.songs) == sorted(other.songs)

    def __add__(self, other):
        """Combine two playlists into a new one (no duplicates)."""
        if not isinstance(other, Playlist):
            return NotImplemented
        combined_name = f"{self.name} + {other.name}"
        # Use dict.fromkeys to preserve order while removing duplicates
        combined_songs = list(dict.fromkeys(self.songs + other.songs))
        return Playlist(combined_name, combined_songs)

    def __contains__(self, song):
        """Support 'song in playlist' syntax."""
        return song in self.songs


# --- Test everything ---

# Create playlists
print("=== Creating Playlists ===")
rock = Playlist("Classic Rock")
rock.add_song("Bohemian Rhapsody")
rock.add_song("Hotel California")
rock.add_song("Stairway to Heaven")
rock.add_song("Bohemian Rhapsody")  # Duplicate!

pop = Playlist("Pop Hits")
pop.add_song("Shape of You")
pop.add_song("Blinding Lights")
pop.add_song("Hotel California")   # Also in rock!

# __str__
print(f"\n=== __str__ (print) ===")
print(f"  {rock}")
print(f"  {pop}")

# __repr__
print(f"\n=== __repr__ (debugging) ===")
print(f"  {repr(rock)}")

# __len__
print(f"\n=== __len__ (len) ===")
print(f"  len(rock) = {len(rock)}")
print(f"  len(pop) = {len(pop)}")

# __contains__
print(f"\n=== __contains__ (in) ===")
print(f"  'Hotel California' in rock? {'Hotel California' in rock}")
print(f"  'Baby Shark' in rock? {'Baby Shark' in rock}")

# __eq__
print(f"\n=== __eq__ (==) ===")
rock_copy = Playlist("Rock Copy", ["Stairway to Heaven", "Hotel California", "Bohemian Rhapsody"])
print(f"  rock == rock_copy (same songs, different order)? {rock == rock_copy}")
print(f"  rock == pop? {rock == pop}")

# __add__
print(f"\n=== __add__ (+) ===")
mega_playlist = rock + pop
mega_playlist.show()
print(f"  (Note: 'Hotel California' appears only once -- no duplicates!)")

# Show original playlists are unchanged
print(f"\n  Original rock still has {len(rock)} songs")
print(f"  Original pop still has {len(pop)} songs")

# Shuffle
print(f"\n=== Shuffle ===")
mega_playlist.shuffle()
mega_playlist.show()

# bool (uses __len__)
print(f"\n=== bool (uses __len__) ===")
empty = Playlist("Empty")
print(f"  bool(rock): {bool(rock)} (has songs)")
print(f"  bool(empty): {bool(empty)} (no songs)")
