import Widdershins.Dial

namespace MastersTools

open Widdershins.Dial

/-- The delivered events for one restoring lap from mark 3 or 4. -/
def dialFrame (enabled secret : Bool) :=
  let card := if enabled then atEight else first
  let mark : Setting := if secret then 4 else 3
  (expand (report card mark)).flatten

theorem dial_frame (enabled : Bool) :
    dialFrame enabled false = dialFrame enabled true ↔ enabled = false := by
  cases enabled <;> decide +kernel

/-- Reordering the three excesses puts the tick on different payments. -/
theorem reordered_triangle : ∃ card : Card, card.credits = [6, 2, 4] ∧
    report card 3 = (2, false) ∧ report card 4 = (1, true) := by
  exact ⟨⟨4, 6, by decide, by decide⟩, by decide +kernel⟩

theorem delivered_lap (enabled secret : Bool)
    (run : Widdershins.Continuation.Requests j (phase (if secret then 4 else 3))
      (if enabled then atEight else first).orders log k f) :
    (log.map Widdershins.Wheel.enriched).flatten = dialFrame enabled secret ∧
      f = phase (if secret then 4 else 3) := by
  obtain ⟨words, _, restored⟩ := request_lap _ _ run
  exact ⟨congrArg List.flatten words, restored⟩

theorem same_twelve_dial_stroke (j : ℕ) : (2 * j) % 12 = (14 * j) % 12 := by
  omega

/-- Pairwise coincidences in the order AB, BC, AC, followed by the optional
seven-dial reading taken on the very same stroke. Later strokes multiply by 1. -/
def swirlFrame (enabled secret : Bool) :=
  let m : ℕ := if secret then 14 else 2
  let b := (3 * m) % 12
  let c := m % 12
  ((decide (0 = b), decide (b = c), decide (0 = c)),
   if enabled then some (decide (m % 7 = 0)) else none)

theorem swirl_frame (enabled : Bool) :
    swirlFrame enabled false = swirlFrame enabled true ↔ enabled = false := by
  cases enabled <;> decide +kernel

def recordThrough {α : Type} (frame : Bool → Bool → α) (enabled : ℕ → Bool)
    (secret : Bool) (n : ℕ) : Fin n → α :=
  fun i => frame (enabled i.val) secret

theorem distinct_records_iff {α : Type} (frame : Bool → Bool → α)
    (detect : ∀ b, frame b false = frame b true ↔ b = false) (enabled : ℕ → Bool) :
    (∃ n, recordThrough frame enabled false n ≠ recordThrough frame enabled true n) ↔
      ∃ i, enabled i = true := by
  constructor
  · rintro ⟨n, different⟩
    by_contra never
    apply different
    funext i
    apply (detect _).2
    cases h : enabled i.val with
    | false => rfl
    | true => exact False.elim (never ⟨i.val, h⟩)
  · rintro ⟨i, on⟩
    refine ⟨i + 1, fun equal => ?_⟩
    have entry := congrFun equal ⟨i, Nat.lt_succ_self i⟩
    change frame (enabled i) false = frame (enabled i) true at entry
    have off := (detect _).1 entry
    simp [on] at off

/-- A decoder has just the finite record at its disposal. -/
theorem finite_decoder_iff {α : Type} [DecidableEq α] (frame : Bool → Bool → α)
    (detect : ∀ b, frame b false = frame b true ↔ b = false) (enabled : ℕ → Bool) :
    (∃ n, ∃ read : (Fin n → α) → Bool,
      read (recordThrough frame enabled false n) = false ∧
      read (recordThrough frame enabled true n) = true) ↔ ∃ i, enabled i = true := by
  rw [← distinct_records_iff frame detect enabled]
  constructor
  · rintro ⟨n, read, low, high⟩
    refine ⟨n, fun equal => ?_⟩
    rw [equal, high] at low
    contradiction
  · rintro ⟨n, different⟩
    refine ⟨n, fun record => decide (record = recordThrough frame enabled true n), ?_⟩
    simp [different]

/-- At stage i the enumeration may emit a proof of either sign. The first
sign found in n steps determines the branch on inputs of length n. -/
def firstSign (scan : ℕ → Option Bool) : ℕ → Option Bool
  | 0 => none
  | n + 1 =>
    match firstSign scan n with
    | some sign => some sign
    | none => scan n

theorem firstSign_none (scan : ℕ → Option Bool) (n : ℕ) :
    firstSign scan n = none ↔ ∀ i < n, scan i = none := by
  induction n with
  | zero => simp [firstSign]
  | succ n ih =>
    have step : firstSign scan (n + 1) = none ↔ firstSign scan n = none ∧ scan n = none := by
      cases h : firstSign scan n <;> simp [firstSign, h]
    rw [step, ih]
    constructor
    · rintro ⟨before, last⟩ i hi
      rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with earlier | rfl
      · exact before i earlier
      · exact last
    · intro before
      exact ⟨fun i hi => before i (Nat.lt_succ_of_lt hi), before n (Nat.lt_succ_self n)⟩

def answer {X : Type} (scan : ℕ → Option Bool) (size : X → ℕ)
    (ordinary hard : X → Bool) (x : X) : Bool :=
  match firstSign scan (size x) with
  | none => ordinary x
  | some true => hard x
  | some false => false

theorem firstSign_later {scan : ℕ → Option Bool} {t n : ℕ} {sign : Bool}
    (found : firstSign scan t = some sign) (later : t ≤ n) : firstSign scan n = some sign := by
  have persists (k : ℕ) : firstSign scan (t + k) = some sign := by
    induction k with
    | zero => simpa using found
    | succ k ih => simp [firstSign, ih]
  obtain ⟨k, length⟩ := Nat.exists_eq_add_of_le later
  exact length ▸ persists k

theorem answer_after {X : Type} (scan : ℕ → Option Bool) (size : X → ℕ)
    (ordinary hard : X → Bool) (x : X) {t : ℕ} {sign : Bool}
    (found : firstSign scan t = some sign) (later : t ≤ size x) :
    answer scan size ordinary hard x = (if sign then hard x else false) := by
  have chosen := firstSign_later found later
  cases sign <;> simp [answer, chosen]

/-- Edgeless graphs in §8 give the arbitrarily large inputs in the hypothesis. -/
theorem uniform_agreement_iff {X : Type} (scan : ℕ → Option Bool) (size : X → ℕ)
    (ordinary hard : X → Bool)
    (markers : ∀ t, ∃ x, t < size x ∧ ordinary x = true ∧ hard x = false) :
    (∀ x, answer scan size ordinary hard x = ordinary x) ↔ ∀ i, scan i = none := by
  constructor
  · intro agree i
    obtain ⟨x, large, yes, no⟩ := markers i
    have h := agree x
    cases e : firstSign scan (size x) with
    | none => exact (firstSign_none scan (size x)).1 e i large
    | some sign => cases sign <;> simp [answer, e, yes, no] at h
  · intro never x
    have h := (firstSign_none scan (size x)).2 (fun i _ => never i)
    simp [answer, h]

/-- The half-open interval of fractional digit positions occupied by one
transposition in (12). Positions on the tape start at one. -/
def levelStart (d : ℕ) := (d + 1) * 2 ^ d + 2
def blockStart (d : ℕ) := levelStart d + d + 1
def blockPast (d : ℕ) := levelStart d + 2 * d + 4

theorem block_width (d : ℕ) : blockPast d = blockStart d + (d + 3) := by
  unfold blockPast blockStart
  omega

theorem gap_width (d : ℕ) :
    blockStart (d + 1) = blockPast d + ((d + 3) * (2 ^ d - 1) + 1) := by
  have pow_pos : 1 ≤ (2 : ℕ) ^ d := Nat.succ_le_of_lt (pow_pos (by decide) d)
  obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le pow_pos
  unfold blockPast blockStart levelStart
  rw [pow_succ, hk]
  simp only [Nat.add_sub_cancel_left]
  ring

/-- An ultimately periodic binary sequence with infinitely many ones cannot
have arbitrarily long runs of zeros arbitrarily far out. -/
theorem not_periodic_of_gaps (bits : ℕ → Bool)
    (ones : ∀ n, ∃ j ≥ n, bits j = true)
    (gaps : ∀ n len, ∃ a ≥ n, ∀ k < len, bits (a + k) = false) :
    ¬ ∃ start period, 0 < period ∧ ∀ n ≥ start, bits (n + period) = bits n := by
  rintro ⟨start, period, positive, repeatBit⟩
  obtain ⟨a, late, gap⟩ := gaps start period
  have zeros (k : ℕ) : bits (a + k) = false := by
    induction k using Nat.strong_induction_on with
    | h k ih =>
      by_cases early : k < period
      · exact gap k early
      · have earlier : k - period < k := by omega
        have stepEq := repeatBit (a + (k - period)) (by omega)
        have advance : a + (k - period) + period = a + k := by omega
        rw [advance] at stepEq
        exact stepEq.trans (ih _ earlier)
  obtain ⟨j, after, one⟩ := ones a
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le after
  rw [zeros k] at one
  contradiction

/-- The first map in (16), using any fixed no-instance of the ordinary language. -/
def redirect {X : Type} (scan : ℕ → Option Bool) (size : X → ℕ) (no x : X) : X :=
  if firstSign scan (size x) = some false then no else x

theorem redirect_correct_iff {X : Type} (scan : ℕ → Option Bool) (size : X → ℕ)
    (ordinary hard : X → Bool) (no : X) (reject : ordinary no = false)
    (markers : ∀ t, ∃ x, t ≤ size x ∧ ordinary x = true ∧ hard x = false) :
    (∀ x, answer scan size ordinary hard x = ordinary (redirect scan size no x)) ↔
      ∀ t, firstSign scan t ≠ some true := by
  constructor
  · intro same t pos
    obtain ⟨x, large, yes, rejectHard⟩ := markers t
    have chosen := firstSign_later pos large
    simpa [answer, redirect, chosen, yes, rejectHard] using same x
  · intro never x
    cases h : firstSign scan (size x) with
    | none => simp [answer, redirect, h]
    | some sign =>
      cases sign with
      | false => simp [answer, redirect, h, reject]
      | true => exact False.elim (never _ h)

/-- A valid reduction with unbounded outputs on accepted inputs excludes a negative switch. -/
theorem large_accepted_outputs {X : Type} (scan : ℕ → Option Bool) (size : X → ℕ)
    (ordinary hard : X → Bool) (g : X → X)
    (correct : ∀ x, ordinary x = answer scan size ordinary hard (g x))
    (large : ∀ t, ∃ x, t ≤ size (g x) ∧ ordinary x = true) :
    ∀ t, firstSign scan t ≠ some false := by
  intro t neg
  obtain ⟨x, later, yes⟩ := large t
  have same := correct x
  simp [answer, firstSign_later neg later, yes] at same

namespace Passage

/-- All possible middle words at a depth, in lexicographic order. -/
def payloads : ℕ → List (List Bool)
  | 0 => [[]]
  | d + 1 => (payloads d).map (false :: ·) ++ (payloads d).map (true :: ·)

def layerOnes (d : ℕ) := ((payloads d).map (fun w => w.count true + 2)).sum

def priorOnes : ℕ → ℕ
  | 0 => 1
  | d + 1 => priorOnes d + layerOnes d

theorem payload_count (d : ℕ) : (payloads d).length = 2 ^ d := by
  induction d with
  | zero => rfl
  | succ d ih => simp [payloads, ih, pow_succ, Nat.mul_two]

private theorem sum_add_one {X : Type} (xs : List X) (f : X → ℕ) :
    (xs.map (fun x => f x + 1)).sum = (xs.map f).sum + xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [ih]; omega

theorem layer_step (d : ℕ) : layerOnes (d + 1) = 2 * layerOnes d + 2 ^ d := by
  let f := fun w : List Bool => w.count true + 2
  have upper : (fun w : List Bool => (true :: w).count true + 2) = fun w => f w + 1 := by
    funext w; simp [f]
  simp only [layerOnes, payloads, List.map_append, List.sum_append, List.map_map, Function.comp_def]
  rw [upper, sum_add_one, payload_count]
  simp [f, Nat.two_mul, Nat.add_assoc]
  omega

theorem layer_and_boundary (d : ℕ) :
    2 * layerOnes d = (d + 4) * 2 ^ d ∧ 2 * priorOnes d = (d + 2) * 2 ^ d := by
  induction d with
  | zero => decide
  | succ d ih =>
    obtain ⟨layer, prior⟩ := ih
    rw [layer_step, priorOnes, pow_succ]
    constructor <;> nlinarith only [layer, prior]

theorem next_boundary (d : ℕ) : levelStart (d + 1) = 4 * priorOnes d + 2 := by
  have prior := (layer_and_boundary d).2
  simp only [levelStart, pow_succ]
  nlinarith only [prior]

/-- One new leading one suffices for every prefix of this ordinary layer. -/
theorem above_quarter {d N ones : ℕ} (inside : N < levelStart (d + 1))
    (leading : priorOnes d < ones) : N < 4 * ones := by
  rw [next_boundary] at inside
  omega

/-- Ones among the first k bits of the first atom at depth D (word 1, D zeros, 10). -/
def importedOnes (D k : ℕ) := (if 0 < k then 1 else 0) + (if D + 1 < k then 1 else 0)

/-- Prefix counts for the ordinary tape before the exchange and the imported word afterward. -/
theorem first_quarter (d : ℕ) (count : ℕ → ℕ)
    (before : ∀ N, 0 < N → N < levelStart d → N < 4 * count N)
    (imported : ∀ N, levelStart d ≤ N → N < levelStart d + 4 * levelStart d + 3 →
      count N = priorOnes d + importedOnes (4 * levelStart d) (N + 1 - levelStart d)) :
    let h := (d + 2) * 2 ^ (d + 1) + 4
    4 * count h = h ∧ ∀ N, 0 < N → N < h → N < 4 * count N := by
  have prior := (layer_and_boundary d).2
  have crossing : (d + 2) * 2 ^ (d + 1) + 4 = 4 * (priorOnes d + 1) := by
    rw [pow_succ]; nlinarith only [prior]
  have reached : levelStart d ≤ 4 * (priorOnes d + 1) := by
    unfold levelStart
    nlinarith only [prior, Nat.zero_le (2 ^ d)]
  have enough : priorOnes d + 1 ≤ levelStart d := by
    unfold levelStart
    nlinarith only [prior, Nat.zero_le (d * 2 ^ d)]
  have flat (N : ℕ) (start : levelStart d ≤ N) (endAt : N ≤ 4 * (priorOnes d + 1)) :
      count N = priorOnes d + 1 := by
    rw [imported N start (by omega)]
    have entered : 0 < N + 1 - levelStart d := by omega
    have early : ¬ 4 * levelStart d + 1 < N + 1 - levelStart d := by omega
    simp [importedOnes, entered, early]
  dsimp only
  rw [crossing]
  constructor
  · rw [flat _ reached le_rfl]
  · intro N positive early
    by_cases prev : N < levelStart d
    · exact before N positive prev
    · rw [flat _ (Nat.le_of_not_gt prev) early.le]
      exact early

end Passage

namespace Disagreement

/-- Counts include both signals at depth n+1 before any extra label is printed. -/
def printed (a b : ℕ → ℕ) (n k : ℕ) : Prop :=
  k = n+1 ∨ ((a n < a (n+1) ∨ b n < b (n+1)) ∧
    min (a (n+1)) (b (n+1)) < k ∧ k ≤ max (a (n+1)) (b (n+1)))

theorem first_appearance {a b : ℕ → ℕ} (ha : ∀ n, a n ≤ n) (hb : ∀ n, b n ≤ n) (n : ℕ) :
    printed a b n (n+1) ∧ ∀ i < n, ¬ printed a b i (n+1) := by
  refine ⟨Or.inl rfl, ?_⟩
  intro i hi hit
  have := max_le (ha (i+1)) (hb (i+1))
  rcases hit with h | ⟨_, _, h⟩ <;> omega

def continues (a : ℕ → ℕ) : Prop := ∀ k, ∃ n, k ≤ a n

private theorem settles {a : ℕ → ℕ} (ha : Monotone a) (stops : ¬ continues a) :
    ∃ d, ∀ n ≥ d, a n = a d := by
  unfold continues at stops
  push Not at stops
  obtain ⟨k, bound⟩ := stops
  induction k with
  | zero => exact (Nat.not_lt_zero _ (bound 0)).elim
  | succ k ih =>
    by_cases hit : ∃ d, a d = k
    · obtain ⟨d, hd⟩ := hit
      refine ⟨d, fun n hn => ?_⟩
      have := ha hn
      have := bound n
      omega
    · apply ih
      intro n
      have hn : a n ≠ k := fun h => hit ⟨n, h⟩
      have := bound n
      omega

private theorem later_signal {a : ℕ → ℕ} (ha : Monotone a) (go : continues a) (d k : ℕ) :
    ∃ n ≥ d, a n < a (n+1) ∧ k ≤ a (n+1) := by
  classical
  obtain ⟨m, hm⟩ := go k
  let t := max d m
  have h : ∃ j, a t + 1 ≤ a j := go _
  have ht : t < Nat.find h := by
    by_contra! le
    exact (Nat.not_succ_le_self _) ((Nat.find_spec h).trans (ha le))
  have prev := Nat.find_min h (show Nat.find h - 1 < Nat.find h by omega)
  have hk := hm.trans (ha (show m ≤ Nat.find h from (le_max_right d m).trans ht.le))
  have hnext := Nat.find_spec h
  refine ⟨Nat.find h - 1, (le_max_left d m).trans (show t ≤ Nat.find h - 1 by omega), ?_⟩
  rw [Nat.sub_add_cancel (show 1 ≤ Nat.find h by omega)]
  omega

/-- §9a. A permanent gap between two stopped counters causes no recurrence.
    In the mixed case the labels above the final count recur exactly. -/
theorem recurs_iff {a b : ℕ → ℕ} (ha : Monotone a) (hb : Monotone b) (k : ℕ) :
    (∀ d, ∃ n ≥ d, printed a b n k) ↔
    (continues a ∧ ∀ i, b i < k) ∨ (continues b ∧ ∀ i, a i < k) := by
  constructor
  · intro recurs
    have moving : continues a ∨ continues b := by
      by_contra! both
      obtain ⟨i, fi⟩ := settles ha both.1
      obtain ⟨j, fj⟩ := settles hb both.2
      obtain ⟨n, hn, hit⟩ := recurs (max k (max i j))
      have ni : i ≤ n := by omega
      have nj : j ≤ n := by omega
      have ea := (fi n ni).trans (fi (n+1) (by omega)).symm
      have eb := (fj n nj).trans (fj (n+1) (by omega)).symm
      rcases hit with h | ⟨h, _⟩ <;> omega
    rcases moving with go | go
    · obtain ⟨i, hi⟩ := go k
      refine Or.inl ⟨go, fun j => ?_⟩
      obtain ⟨n, hn, hit⟩ := recurs (max k (max i j))
      have := hi.trans (ha (show i ≤ n+1 by omega))
      have := hb (show j ≤ n+1 by omega)
      rcases hit with h | ⟨_, h, _⟩ <;> omega
    · obtain ⟨j, hj⟩ := go k
      refine Or.inr ⟨go, fun i => ?_⟩
      obtain ⟨n, hn, hit⟩ := recurs (max k (max i j))
      have := hj.trans (hb (show j ≤ n+1 by omega))
      have := ha (show i ≤ n+1 by omega)
      rcases hit with h | ⟨_, h, _⟩ <;> omega
  · rintro (⟨go, low⟩ | ⟨go, low⟩) d
    · obtain ⟨n, hn, up, high⟩ := later_signal ha go d k
      exact ⟨n, hn, Or.inr ⟨Or.inl up, (min_le_right _ _).trans_lt (low _),
        high.trans (le_max_left _ _)⟩⟩
    · obtain ⟨n, hn, up, high⟩ := later_signal hb go d k
      exact ⟨n, hn, Or.inr ⟨Or.inr up, (min_le_left _ _).trans_lt (low _),
        high.trans (le_max_right _ _)⟩⟩

end Disagreement

namespace Terminals

def bitColour (b : Bool) : Fin 3 := if b then 1 else 0

/-- Three fresh vertices form a triangle; each meets its own Boolean terminal. -/
def extendsTriangle (a b c : Bool) : Prop :=
  ∃ i j k : Fin 3, i ≠ j ∧ j ≠ k ∧ k ≠ i ∧
    i ≠ bitColour a ∧ j ≠ bitColour b ∧ k ≠ bitColour c

theorem triangle_iff (a b c : Bool) :
    extendsTriangle a b c ↔ ¬ (a = b ∧ b = c) := by
  unfold extendsTriangle bitColour
  cases a <;> cases b <;> cases c <;> decide +kernel

theorem three_triangles (a b w : Bool) :
    (extendsTriangle a b w ∧ extendsTriangle w a false ∧ extendsTriangle w b false) ↔
      w = !(a && b) := by
  simp only [triangle_iff]
  cases a <;> cases b <;> cases w <;> decide

/-- A pair pinned false forces both input bits true. -/
def marked {ι : Type} (required : ι → Prop) (both : ι → ι → Prop) (i : ι) : Prop :=
  required i ∨ (∃ j, both i j) ∨ ∃ j, both j i

def meetsPins {ι : Type} (required excluded : ι → Prop) (both apart : ι → ι → Prop)
    (ones : ι → Prop) : Prop :=
  (∀ i, required i → ones i) ∧ (∀ i, excluded i → ¬ ones i) ∧
    (∀ i j, both i j → ones i ∧ ones j) ∧ (∀ i j, apart i j → ¬ (ones i ∧ ones j))

theorem pin_extension {ι : Type} (required excluded : ι → Prop) (both apart : ι → ι → Prop) :
    (∃ ones, meetsPins required excluded both apart ones) ↔
      (∀ i, excluded i → ¬ marked required both i) ∧
      (∀ i j, apart i j → ¬ (marked required both i ∧ marked required both j)) := by
  constructor
  · rintro ⟨ones, req, exc, pair, sep⟩
    have forced (i : ι) : marked required both i → ones i := by
      rintro (h | ⟨j, h⟩ | ⟨j, h⟩)
      · exact req i h
      · exact (pair i j h).1
      · exact (pair j i h).2
    exact ⟨fun i h m => exc i h (forced i m),
           fun i j h m => sep i j h ⟨forced i m.1, forced j m.2⟩⟩
  · rintro ⟨exc, sep⟩
    exact ⟨marked required both, fun _ h => Or.inl h, exc,
           fun i j h => ⟨Or.inr (Or.inl ⟨j, h⟩), Or.inr (Or.inr ⟨i, h⟩)⟩, sep⟩

end Terminals

/-- The compiler from ordinary inputs emits its padded machine graph after a positive sign. -/
def compileIfPositive {X : Type} (scan : ℕ → Option Bool) (size : X → ℕ) (emit : X → X)
    (x : X) : X := if firstSign scan (size x) = some true then emit x else x

theorem compiler_correct_iff {X : Type} (scan : ℕ → Option Bool) (size : X → ℕ)
    (ordinary hard : X → Bool) (emit : X → X)
    (encoded : ∀ x, hard (emit x) = ordinary x) (grows : ∀ x, size x ≤ size (emit x))
    (markers : ∀ t, ∃ x, t ≤ size x ∧ ordinary x = true) :
    (∀ x, answer scan size ordinary hard (compileIfPositive scan size emit x) = ordinary x) ↔
      ∀ t, firstSign scan t ≠ some false := by
  constructor
  · intro correct t neg
    obtain ⟨x, large, yes⟩ := markers t
    have chosen := firstSign_later neg large
    simpa [compileIfPositive, answer, chosen, yes] using correct x
  · intro never x
    cases h : firstSign scan (size x) with
    | none => simp [compileIfPositive, answer, h]
    | some sign =>
      cases sign with
      | false => exact False.elim (never _ h)
      | true => simp [compileIfPositive, answer, h, firstSign_later h (grows x), encoded]

/-- On edgeless inputs both signed branches reject. -/
theorem edgeless_answer (scan : ℕ → Option Bool) (length : ℕ → ℕ) (n : ℕ) :
    answer scan length (fun _ => true) (fun _ => false) n = true ↔
      firstSign scan (length n) = none := by
  cases h : firstSign scan (length n) with
  | none => simp [answer, h]
  | some sign => cases sign <;> simp [answer, h]

/-- With the first graph accepted, the one-step implication along the edgeless graphs
is equivalent to the absence of all proof events. Index zero denotes the first graph. -/
theorem edgeless_step_iff (scan : ℕ → Option Bool) (length : ℕ → ℕ)
    (base : firstSign scan (length 0) = none) (unbounded : ∀ i, ∃ n, i < length n) :
    (∀ n, answer scan length (fun _ => true) (fun _ => false) n = true →
          answer scan length (fun _ => true) (fun _ => false) (n + 1) = true) ↔
      ∀ i, scan i = none := by
  simp only [edgeless_answer]
  constructor
  · intro step i
    have noEvent : ∀ n, firstSign scan (length n) = none := Nat.rec base step
    obtain ⟨n, large⟩ := unbounded i
    exact (firstSign_none scan _).1 (noEvent n) i large
  · intro never n _
    exact (firstSign_none scan _).2 (fun i _ => never i)

/-- The first emitted proof has a stage in the scan, with no earlier output. -/
private theorem firstSign_witness (scan : ℕ → Option Bool) (sign : Bool) (n : ℕ) :
    firstSign scan n = some sign →
      ∃ t < n, scan t = some sign ∧ ∀ u < t, scan u = none := by
  induction n with
  | zero => simp [firstSign]
  | succ n ih =>
    intro found
    cases h : firstSign scan n with
    | none =>
      exact ⟨n, Nat.lt_succ_self n, by simpa [firstSign, h] using found,
        (firstSign_none scan n).1 h⟩
    | some b =>
      have same : b = sign := by simpa [firstSign, h] using found
      subst b
      obtain ⟨t, ht, emits, before⟩ := ih h
      exact ⟨t, Nat.lt_succ_of_lt ht, emits, before⟩

/-- Excluding one first sign is equivalent to finding the other strictly earlier. -/
theorem earlier_opposite_iff (scan : ℕ → Option Bool) (sign : Bool) :
    (∀ n, firstSign scan n ≠ some sign) ↔
      ∀ t, scan t = some sign → ∃ u < t, scan u = some (!sign) := by
  constructor
  · intro excluded t emits
    cases h : firstSign scan t with
    | none => exact (excluded (t + 1) (by simpa [firstSign, h] using emits)).elim
    | some b =>
      have different : b ≠ sign := by
        rintro rfl
        exact excluded t h
      have opposite : b = !sign := by cases b <;> cases sign <;> simp_all
      obtain ⟨u, hu, found, _⟩ := firstSign_witness scan b t h
      exact ⟨u, hu, opposite ▸ found⟩
  · intro earlier n found
    obtain ⟨t, _, emits, before⟩ := firstSign_witness scan sign n found
    obtain ⟨u, hu, opposite⟩ := earlier t emits
    rw [before u hu] at opposite
    contradiction

/-- An increasing change of clock preserves strict precedence when the other ticks are silent. -/
theorem earlier_opposite_retimed (scan delayed : ℕ → Option Bool) (time : ℕ → ℕ)
    (increasing : StrictMono time)
    (events : ∀ t s, delayed t = some s ↔ ∃ u, time u = t ∧ scan u = some s) (sign : Bool) :
    (∀ t, delayed t = some sign → ∃ u < t, delayed u = some (!sign)) ↔
      (∀ t, scan t = some sign → ∃ u < t, scan u = some (!sign)) := by
  constructor
  · intro before t emits
    obtain ⟨v, earlier, opposite⟩ := before (time t) ((events _ _).2 ⟨t, rfl, emits⟩)
    obtain ⟨u, rfl, source⟩ := (events _ _).1 opposite
    exact ⟨u, increasing.lt_iff_lt.mp earlier, source⟩
  · intro before v emits
    obtain ⟨t, rfl, source⟩ := (events _ _).1 emits
    obtain ⟨u, earlier, opposite⟩ := before t source
    exact ⟨time u, increasing earlier, (events _ _).2 ⟨u, rfl, opposite⟩⟩

/-- Equation (25), given the three branch properties proved for K in the paper. -/
theorem proof_order_transfer (scan : ℕ → Option Bool) (θ σ : Prop)
    (hard : ∀ n, firstSign scan n = some true → ¬θ)
    (finite : ∀ n, firstSign scan n = some false → θ)
    (ordinary : (∀ n, firstSign scan n = none) → (θ ↔ σ)) :
    (θ ↔ σ) ↔
      (σ → ∀ t, scan t = some true → ∃ u < t, scan u = some false) ∧
      (¬σ → ∀ t, scan t = some false → ∃ u < t, scan u = some true) := by
  classical
  have pos := earlier_opposite_iff scan true
  have neg := earlier_opposite_iff scan false
  simp only [Bool.not_true, Bool.not_false] at pos neg
  rw [← pos, ← neg]
  constructor
  · intro equiv
    exact ⟨fun yes n first => hard n first (equiv.mpr yes),
      fun no n first => no (equiv.mp (finite n first))⟩
  · rintro ⟨underYes, underNo⟩
    by_cases positive : ∃ n, firstSign scan n = some true
    · obtain ⟨n, first⟩ := positive
      exact ⟨fun h => (hard n first h).elim, fun yes => (underYes yes n first).elim⟩
    by_cases negative : ∃ n, firstSign scan n = some false
    · obtain ⟨n, first⟩ := negative
      have yes : σ := Classical.byContradiction (fun no => underNo no n first)
      exact ⟨fun _ => yes, fun _ => finite n first⟩
    apply ordinary
    intro n
    cases h : firstSign scan n with
    | none => rfl
    | some b =>
      cases b with
      | false => exact (negative ⟨n, h⟩).elim
      | true => exact (positive ⟨n, h⟩).elim

namespace ProofOrder

/-- §16c. If both signs occur, recovering the sign from the answer
    is equivalent to having a unique orientation that works everywhere. -/
theorem identification {M : Type*} (sign answer : M → Bool)
    (left : ∃ m, sign m = false) (right : ∃ m, sign m = true) :
    (∀ x y, sign x ≠ sign y → answer x ≠ answer y) ↔
      ∃! i : Bool, ∀ x, answer x = if sign x then !i else i := by
  obtain ⟨a, ha⟩ := left
  obtain ⟨b, hb⟩ := right
  have flip (x y : Bool) (h : x ≠ y) : x = !y := by
    cases x <;> cases y <;> simp_all
  constructor
  · intro sep
    refine ⟨answer a, ?_, fun i works => ?_⟩
    · intro x
      cases hx : sign x with
      | true => exact flip _ _ (sep x a (by simp [hx, ha]))
      | false =>
        have leftEq := flip _ _ (sep x b (by simp [hx, hb]))
        have rightEq := flip _ _ (sep a b (by simp [ha, hb]))
        exact leftEq.trans rightEq.symm
    · simpa [ha] using (works a).symm
  · rintro ⟨i, works, _⟩ x y h
    rw [works x, works y]
    cases hx : sign x <;> cases hy : sign y <;> cases i <;> simp [hx, hy] at h ⊢

/- In the Lindenbaum algebra x ≤ y means T proves x → y. The hypotheses here
   are the derivability conditions and diagonal lemma, not reflection. -/
variable {F : Type*} [BooleanAlgebra F] (box : F → F)
    (lift : Monotone box)
    (mp : ∀ x y, box (x ⇨ y) ⊓ box x ≤ box y)
    (iterate : ∀ x, box x ≤ box (box x))
    (diagonal : ∀ x, ∃ j, j = (box j ⇨ x))

include lift mp iterate diagonal in
theorem formalized_lob (d : F) : box (box d ⇨ d) ≤ box d := by
  obtain ⟨j, fixed⟩ := diagonal d
  have step : box j ≤ box d :=
    (le_inf (lift fixed.le) (iterate j)).trans (mp (box j) d)
  have reflect : (box d ⇨ d) ≤ j := (himp_le_himp_right step).trans fixed.ge
  exact (lift reflect).trans step

include lift mp in
/-- A finite first-event trace w proves its own occurrence. On that event
    a proof of x can be converted to a proof of y, without reflecting x. -/
theorem replay (w x y : F) (cert : w ≤ box w) (useTrace : w ⊓ x ≤ y) :
    w ⊓ box x ≤ box y := by
  have link : w ≤ box (x ⇨ y) := cert.trans (lift (le_himp_iff.mpr useTrace))
  exact (inf_le_inf_right _ link).trans (mp x y)

include lift mp in
/-- §16e. For either sign x of a held sentence, the first event selects
    one of two signed conclusions d. A proof of either forces a restart. -/
theorem paired_release (x : F) (w d : Bool → F)
    (covered : box x ≤ w false ⊔ w true) (cert : ∀ i, w i ≤ box (w i))
    (orders : ∀ i, w i ⊓ x ≤ d i) (restart : ∀ i, box (d i) ≤ box ⊥) :
    box x ≤ box ⊥ := by
  have step (i) : w i ⊓ box x ≤ box ⊥ :=
    (replay box lift mp _ _ _ (cert i) (orders i)).trans (restart i)
  apply le_trans (le_inf covered (le_refl _))
  rw [inf_comm, inf_sup_left, inf_comm (box x), inf_comm (box x)]
  exact sup_le (step false) (step true)

include lift mp iterate diagonal in
/-- The comparison cannot be won by a proof whose own arrival would
    make its conclusion imply consistency. This includes a refuted conclusion. -/
theorem agreement_first (w x : F) (cert : w ≤ box w) (proof : w ≤ box x)
    (response : w ⊓ x ≤ (box ⊥)ᶜ) : w ≤ box ⊥ := by
  have self : w ≤ box (box ⊥ ⇨ ⊥) := by
    apply le_trans (le_inf (le_refl w) proof)
    apply replay box lift mp _ _ _ cert
    exact response.trans (le_himp_iff.mpr
      (le_of_eq (by simp : (box ⊥)ᶜ ⊓ box ⊥ = ⊥)))
  exact self.trans (formalized_lob box lift mp iterate diagonal ⊥)

include lift mp iterate diagonal in
/-- In the fragment's Lindenbaum algebra, proving the reverse order is
    equivalent to identifying the forward order with consistency. A violation
    of the reverse order is a finite trace and certifies itself. -/
theorem price_of_agreement (a b : F)
    (safe : (box ⊥)ᶜ ≤ a) (silent : a ⊓ b ≤ (box ⊥)ᶜ)
    (order : bᶜ ≤ a) (cert : bᶜ ≤ box bᶜ) :
    b = ⊤ ↔ a = (box ⊥)ᶜ := by
  constructor
  · intro proved
    rw [proved, inf_top_eq] at silent
    exact le_antisymm silent safe
  · intro price
    have bad : bᶜ ≤ box ⊥ :=
      agreement_first box lift mp iterate diagonal bᶜ a cert
        (cert.trans (lift order)) (inf_le_right.trans price.le)
    have none : bᶜ ≤ ⊥ :=
      (le_inf bad (order.trans price.le)).trans (by simp)
    simpa using (bot_unique none : bᶜ = ⊥)

/-- The two agreement questions in §16d share a row by (25c). -/
inductive Reading
  | transfer (order : Bool)
  | agreement (positive : Bool)
  | held (component positive : Bool)

def Reading.order : Reading → Bool → Bool
  | .transfer i, _ => i
  | .agreement false, _ => false
  | .agreement true, j | .held .., j => j

/-- In the Lindenbaum algebra actual proofs give the following constraints.
    For disagreement it suffices that equality is impossible. -/
def Reading.constraint (J : Bool → F) : Reading → Prop
  | .transfer _ => True
  | .agreement true => J false = J true
  | .agreement false => J false ≠ J true
  | .held j true => J j = ⊤
  | .held j false => J j = ⊥

/-- Filter the original scan to the table, preserving the silent ticks.
    Under consistency the old columns are distinct and neither is decided.
    Any hit therefore has a transfer at or before it, strictly before an
    agreement proof. The winning column is forced on both components. -/
theorem calibration_precedence (D J : Bool → F) (scan : ℕ → Option Reading)
    (distinct : D false ≠ D true)
    (openColumn : ∀ i, D i ≠ ⊤ ∧ D i ≠ ⊥)
    (proofs : ∀ n q, scan n = some q → q.constraint J)
    (trace : ∀ n q, scan n = some q → (∀ u < n, scan u = none) →
      ∀ j, J j = D (q.order j))
    (t : ℕ) (q : Reading) (hit : scan t = some q) :
    ∃ u ≤ t, ∃ i, scan u = some (.transfer i) ∧
      (∀ j, J j = D i) ∧ (q ≠ .transfer i → u < t) := by
  classical
  have existsHit : ∃ n, scan n ≠ none := ⟨t, by simp [hit]⟩
  let u := Nat.find existsHit
  have early : u ≤ t := Nat.find_min' existsHit (by simp [hit])
  have before : ∀ m < u, scan m = none :=
    fun m h => not_not.mp (Nat.find_min existsHit h)
  obtain ⟨r, hr⟩ := Option.ne_none_iff_exists'.mp (Nat.find_spec existsHit)
  have route := trace u r hr before
  have valid := proofs u r hr
  cases r with
  | transfer i =>
    refine ⟨u, early, i, hr, route, fun ne => lt_of_le_of_ne early ?_⟩
    intro eq
    exact ne (Option.some.inj (hit.symm.trans (eq ▸ hr)))
  | agreement positive =>
    cases positive
    · exact (valid ((route false).trans (route true).symm)).elim
    · exact (distinct ((route false).symm.trans (valid.trans (route true)))).elim
  | held j positive =>
    cases positive
    · exact ((openColumn j).2 ((route j).symm.trans valid)).elim
    · exact ((openColumn j).1 ((route j).symm.trans valid)).elim

include lift mp iterate diagonal in
/-- In §16a take (f,d) = (B,¬A) or (¬B,A), and bad = ¬Con(T).
    Any proof that could be withheld forces the new enumeration to restart output. -/
theorem release (f d bad : F) (onSwitch : f ⊓ bad ≤ d) (trigger : box d ≤ bad) :
    box f ≤ bad := by
  have h : f ≤ box d ⇨ d := le_himp_iff.mpr ((inf_le_inf_left f trigger).trans onSwitch)
  exact (lift h).trans ((formalized_lob box lift mp iterate diagonal d).trans trigger)

include lift mp iterate diagonal in
/-- One of the converse bounds of (30e). A proof in the fragment is also
    a T-proof. Reflection is used only for the fragment. -/
theorem fragment_bound (a d hit other proof : F) (select : hit ≤ d)
    (trigger : box d ≤ hit ⊔ other) (exclude : Disjoint a other)
    (embed : proof ≤ box a) (reflect : proof ≤ a) : proof ≤ hit := by
  have cut : a ⊓ (hit ⊔ other) ≤ hit := by
    rw [inf_sup_left, disjoint_iff.mp exclude, sup_bot_eq]
    exact inf_le_right
  have detect := release box lift mp iterate diagonal a d (hit ⊔ other)
    (cut.trans select) trigger
  exact (le_inf reflect (embed.trans detect)).trans cut

include lift mp iterate diagonal in
/-- For a fixed sentence a, pos i and neg i are its two proof assertions
    for fragment i. This avoids assuming that provability in a smaller
    theory respects equivalence in T. The index is chosen outside T. -/
theorem sign_interval {I : Type*} (a θ firstNeg firstPos : F) (pos neg : I → F)
    (finite : firstNeg ≤ θ) (hard : firstPos ≤ θᶜ)
    (positive : box θ ≤ firstNeg ⊔ firstPos) (negative : box θᶜ ≤ firstPos ⊔ firstNeg)
    (includePos : ∀ i, pos i ≤ box a) (includeNeg : ∀ i, neg i ≤ box aᶜ)
    (reflectPos : ∀ i, pos i ≤ a) (reflectNeg : ∀ i, neg i ≤ aᶜ)
    (certify : firstNeg ≤ a → a ≤ firstPosᶜ →
      ∃ i, firstNeg ≤ pos i ∧ firstPos ≤ neg i) :
    (firstNeg ≤ a ∧ a ≤ firstPosᶜ) ↔ ∃ i, pos i = firstNeg ∧ neg i = firstPos := by
  constructor
  · rintro ⟨lo, hi⟩
    obtain ⟨i, yes, no⟩ := certify lo hi
    refine ⟨i, le_antisymm ?_ yes, le_antisymm ?_ no⟩
    · exact fragment_bound box lift mp iterate diagonal a θ _ _ _ finite positive
        (le_compl_iff_disjoint_right.mp hi) (includePos i) (reflectPos i)
    · exact fragment_bound box lift mp iterate diagonal aᶜ θᶜ _ _ _ hard negative
        (disjoint_compl_left_iff.mpr lo) (includeNeg i) (reflectNeg i)
  · rintro ⟨i, yes, no⟩
    exact ⟨yes.ge.trans (reflectPos i), le_compl_iff_le_compl.mp (no.ge.trans (reflectNeg i))⟩

/-- The two modified sentences can differ precisely on the silent branch. -/
theorem silent_branch (pos neg consistent a b : Prop) (silence : consistent ↔ ¬(pos ∨ neg)) :
    ((neg ∨ (¬pos ∧ a)) ↔ (neg ∨ (¬pos ∧ b))) ↔ (consistent → (a ↔ b)) := by
  by_cases n : neg
  · simp [silence, n]
  by_cases p : pos <;> simp [silence, n, p]

/-- §22j. Once both end proofs are present the other emissions keep their
    places. The four cases allow either requested sign at either end. -/
theorem transposed_block {X : Type*} (p q : X) (middle : List X)
    (sign : X → Option Bool) (old want : Bool) (hp : sign p = some old)
    (hq : sign q = some (!old)) :
    let block := if old = want then p :: (middle ++ [q]) else q :: (middle ++ [p])
    block.Perm (p :: (middle ++ [q])) ∧ block.head?.bind sign = some want := by
  have turn (a b : X) : (a :: (middle ++ [b])).Perm (a :: b :: middle) :=
    List.Perm.cons a (List.perm_append_comm (l₁ := middle) (l₂ := [b]))
  have swap := (turn q p).trans ((List.Perm.swap p q middle).trans (turn p q).symm)
  cases old <;> cases want <;> simp [hp, hq, swap]

/-- §22j. The finite decision (30k), reflection and the two branch
    descriptions give the transfer before completeness is assumed.
    The condition that releases held proofs is then precisely (30l). -/
theorem release_criterion (B σ bad yes no : F)
    (decision : bad ≤ yes ⊔ no) (positive : yes ≤ σ) (negative : no ≤ σᶜ)
    (choice : B ⊓ bad = yes ⊓ bad) (silence : B ⊓ badᶜ = σ ⊓ badᶜ) :
    B = σ ∧ (box B ⊔ box Bᶜ ≤ bad ↔ box σ ⊔ box σᶜ ≤ bad) := by
  have exclude : σ ⊓ no = ⊥ :=
    disjoint_iff.mp (le_compl_iff_disjoint_right.mp negative).symm
  have decide : σ ⊓ bad ≤ yes := by
    apply le_trans (inf_le_inf_left σ decision)
    rw [inf_sup_left, exclude, sup_bot_eq]
    exact inf_le_right
  have agree : yes ⊓ bad = σ ⊓ bad :=
    le_antisymm (inf_le_inf_right bad positive) (le_inf decide inf_le_right)
  have eq : B = σ := calc
    B = B ⊓ bad ⊔ B ⊓ badᶜ := sup_inf_inf_compl.symm
    _ = σ ⊓ bad ⊔ σ ⊓ badᶜ := by rw [choice, agree, silence]
    _ = σ := sup_inf_inf_compl
  exact ⟨eq, by rw [eq]⟩

end ProofOrder

/-- In §12i.16 each two distinct reports are alternatives on some later question. -/
theorem late_pair {Report Mark Question : Type*} (mark : Report → Mark)
    (answer : Mark → Question → Bool)
    (separate : ∀ x y, x ≠ y → ∃ q, answer (mark x) q ≠ answer (mark y) q) :
    Function.Injective mark := by
  intro x y same
  by_contra h
  obtain ⟨q, conflict⟩ := separate x y h
  exact conflict (congrArg (fun m => answer m q) same)

/-- The three possible replies of §21, with the finite graph witness represented by Q. -/
theorem checked_reply_iff {X : Type} (scan : ℕ → Option Bool) (Q : X → Prop) :
    (∀ t x, scan t ≠ some true ∨ (∃ u < t, scan u = some false) ∨ Q x) ↔
      ((∃ n, firstSign scan n = some true) → ∀ x, Q x) := by
  classical
  constructor
  · rintro replies ⟨n, first⟩ x
    obtain ⟨t, _, positive, before⟩ := firstSign_witness scan true n first
    rcases replies t x with absent | earlier | witness
    · exact (absent positive).elim
    · obtain ⟨u, hu, negative⟩ := earlier
      rw [before u hu] at negative
      contradiction
    · exact witness
  · intro underPositive t x
    by_cases emits : scan t = some true
    · by_cases first : ∃ n, firstSign scan n = some true
      · exact Or.inr (Or.inr (underPositive first x))
      · have excluded : ∀ n, firstSign scan n ≠ some true := fun n h => first ⟨n, h⟩
        exact Or.inr (Or.inl ((earlier_opposite_iff scan true).1 excluded t emits))
    · exact Or.inl emits

namespace IdentityDelay

/-- The push and identity-pop fragment of §20. An atom denotes the next head instruction. -/
inductive Term where
  | atom (label : ℕ)
  | identity
  | marked (label : Bool)
  | app (head arg : Term)

structure State where
  head : Term
  stack : List Term
  ticks : ℕ
  /-- Most recent marked pop first. -/
  marks : List Bool

def step : State → State
  | ⟨.app f x, stack, t, marks⟩ => ⟨f, x :: stack, t + 1, marks⟩
  | ⟨.identity, x :: stack, t, marks⟩ => ⟨x, stack, t + 1, marks⟩
  | ⟨.marked b, x :: stack, t, marks⟩ => ⟨x, stack, t + 1, b :: marks⟩
  | state => state

def run : ℕ → State → State
  | 0, state => state
  | n + 1, state => run n (step state)

def wrap : ℕ → Term → Term
  | 0, v => v
  | n + 1, v => .app .identity (wrap n v)

theorem exact_delay (n : ℕ) (v : Term) (stack : List Term) (t : ℕ) (marks : List Bool) :
    run (2 * n) ⟨wrap n v, stack, t, marks⟩ = ⟨v, stack, t + 2 * n, marks⟩ := by
  induction n generalizing t with
  | zero => simp [wrap, run]
  | succ n ih =>
    rw [Nat.mul_succ]
    change run (2 * n) ⟨wrap n v, stack, t + 1 + 1, marks⟩ = _
    rw [ih]
    congr 1
    omega

/-- The body of the challenge after substituting the marked identities and the terminal. -/
def challengeBody : List Bool → Term → Term
  | [], v => v
  | b :: w, v => .app (.marked b) (challengeBody w v)

theorem exact_record (w : List Bool) (v : Term) (stack : List Term) (t : ℕ) (marks : List Bool) :
    run (2 * w.length) ⟨challengeBody w v, stack, t, marks⟩ =
      ⟨v, stack, t + 2 * w.length, w.reverse ++ marks⟩ := by
  induction w generalizing t marks with
  | nil => simp [challengeBody, run]
  | cons b w ih =>
    rw [List.length_cons, Nat.mul_succ]
    change run (2 * w.length) ⟨challengeBody w v, stack, t + 1 + 1, b :: marks⟩ = _
    rw [ih]
    simp [List.reverse_cons, List.append_assoc]
    omega

end IdentityDelay

namespace ProofComparison

/-- Finite certification in §22a. The predicates count proofs and misses through
    a length. The last rule records the construction of a proof from the finite
    negative tests below b, discharging θ if the extension has been refuted. -/
structure Tests (W : Type) where
  small : W → ℕ → Prop
  large : W → ℕ → Prop
  miss : W → ℕ → Prop
  refuted : Prop
  baseCheck : ∀ w l, small w l → miss w l
  extensionCheck : ∀ w l, large w l → ¬miss w l → refuted
  includeProof : ∀ w l, small w l → ∃ k, large w k
  explode : refuted → ∀ w, ∃ k, large w k
  finish : ∀ w b, miss w b → (∀ l < b, ¬small w l) →
    (refuted ∨ ∀ l < b, ¬large w l) → ∃ k, small w k

variable {W : Type} (t : Tests W)

/-- The least miss allows us to use a shorter proof in the extension even
    when that proof does not supply the miss. -/
theorem base_iff (w : W) : (∃ l, t.small w l) ↔ ∃ l, t.miss w l := by
  classical
  constructor
  · rintro ⟨l, h⟩
    exact ⟨l, t.baseCheck w l h⟩
  · intro h
    let b := Nat.find h
    by_cases early : ∃ l < b, t.small w l
    · obtain ⟨l, _, proof⟩ := early
      exact ⟨l, proof⟩
    apply t.finish w b (Nat.find_spec h) (fun l lt proof => early ⟨l, lt, proof⟩)
    by_cases other : ∃ l < b, t.large w l
    · obtain ⟨l, lt, proof⟩ := other
      exact Or.inl (t.extensionCheck w l proof (Nat.find_min h lt))
    · exact Or.inr (fun l lt proof => other ⟨l, lt, proof⟩)

theorem extension_iff (w : W) :
    (∃ l, t.large w l) ↔ (∃ l, t.miss w l) ∨ t.refuted := by
  classical
  constructor
  · rintro ⟨l, proof⟩
    by_cases found : t.miss w l
    · exact Or.inl ⟨l, found⟩
    · exact Or.inr (t.extensionCheck w l proof found)
  · rintro (found | bad)
    · obtain ⟨l, proof⟩ := (base_iff t w).mpr found
      exact t.includeProof w l proof
    · exact t.explode bad w

theorem elimination :
    (∀ w, (∃ l, t.large w l) → ∃ k, t.small w k) ↔
    (t.refuted → ∀ w, ∃ k, t.miss w k) := by
  constructor
  · exact fun remove bad w => (base_iff t w).mp (remove w (t.explode bad w))
  · intro separate w proof
    apply (base_iff t w).mpr
    exact ((extension_iff t w).mp proof).elim id (fun bad => separate bad w)

/-- Even restricting the proposed length bound to common theorems rules
    out a refutation, given the padded examples of §22b. -/
theorem bounded_common (bound : ℕ → ℕ) (weakens : ∀ w l, t.miss w l → t.miss w (bound l))
    (padding : t.refuted → ∃ w l, t.large w l ∧ (∃ k, t.miss w k) ∧ ¬t.miss w (bound l)) :
    (∀ w l, t.large w l → (∃ k, t.small w k) → t.miss w (bound l)) ↔ ¬t.refuted := by
  constructor
  · intro estimate bad
    obtain ⟨w, l, proof, eventually, late⟩ := padding bad
    exact late (estimate w l proof ((base_iff t w).mpr eventually))
  · intro consistent w l proof _
    exact weakens w l (Classical.byContradiction fun h =>
      consistent (t.extensionCheck w l proof h))

/-- §22c. Positive and negative tests through a length in the consistent
    theory J. A negative answer or a miss can witness the first disjunct.
    A positive proof cuts off both the remaining witnesses and the last disjunct. -/
structure Race where
  miss : ℕ → Prop
  pos : ℕ → Prop
  neg : ℕ → Prop
  consistent : ∀ p s, pos p → neg s → False
  certify : ∀ s, neg s → ¬pos s → ∃ p, pos p
  exclude : ∀ p, pos p → (∀ l < p, ¬miss l) → (∀ l < p, ¬neg l) → ∃ s, neg s

theorem Race.no_negative (r : Race) (s : ℕ) : ¬r.neg s := by
  intro h
  obtain ⟨p, hp⟩ := r.certify s h (fun u => r.consistent s s u h)
  exact r.consistent p s hp h

theorem Race.earlier (r : Race) (p : ℕ) (h : r.pos p) : ∃ l < p, r.miss l := by
  by_contra none
  obtain ⟨s, hs⟩ := r.exclude p h (fun l lt u => none ⟨l, lt, u⟩)
    (fun l _ => r.no_negative l)
  exact r.no_negative s hs

/-- The actual guarded tests can be weaker than those in J. The two
    hypotheses about the extension express J = R unless R is refuted. -/
theorem Race.signed_records (r : Race) (D bad fp fn rp rn : Prop) (x y : ℕ → Prop)
    (plus : ∀ l, x l → r.pos l) (minus : ∀ l, y l → r.neg l)
    (includePos : fp → ∃ l, r.pos l) (includeNeg : fn → ∃ l, r.neg l)
    (finish : ∀ b, r.miss b → ¬r.pos b → fp)
    (extendPos : rp ↔ (∃ l, r.pos l) ∨ bad)
    (extendNeg : rn ↔ (∃ l, r.neg l) ∨ bad) :
    (((∃ l, (r.miss l ∨ y l) ∧ ¬x l) ∨ (D ∧ ∀ l, ¬x l)) ↔ (∃ l, r.miss l) ∨ D) ∧
    (fp ↔ ∃ l, r.miss l) ∧ ¬fn ∧ (rp ↔ (∃ l, r.miss l) ∨ bad) ∧ (rn ↔ bad) := by
  classical
  have first (h : ∃ l, r.miss l) : ∃ b, r.miss b ∧ ¬r.pos b := by
    refine ⟨Nat.find h, Nat.find_spec h, ?_⟩
    intro hp
    obtain ⟨l, lt, early⟩ := r.earlier _ hp
    exact Nat.find_min h lt early
  have pos : (∃ l, r.pos l) ↔ ∃ l, r.miss l := by
    constructor
    · rintro ⟨p, hp⟩
      obtain ⟨l, _, hl⟩ := r.earlier p hp
      exact ⟨l, hl⟩
    · intro h
      obtain ⟨b, m, none⟩ := first h
      exact includePos (finish b m none)
  have neg : ¬∃ l, r.neg l := fun ⟨l, h⟩ => r.no_negative l h
  refine ⟨?_, ?_, fun h => neg (includeNeg h), extendPos.trans (or_congr pos Iff.rfl), ?_⟩
  · constructor
    · rintro (⟨l, (m | n), _⟩ | ⟨d, _⟩)
      · exact Or.inl ⟨l, m⟩
      · exact (r.no_negative l (minus l n)).elim
      · exact Or.inr d
    · intro h
      by_cases found : ∃ l, r.miss l
      · obtain ⟨b, m, none⟩ := first found
        exact Or.inl ⟨b, Or.inl m, fun hb => none (plus b hb)⟩
      · exact Or.inr ⟨h.resolve_left found, fun l u => found (pos.mp ⟨l, plus l u⟩)⟩
  · refine ⟨fun h => pos.mp (includePos h), ?_⟩
    intro h
    obtain ⟨b, m, none⟩ := first h
    exact finish b m none
  · simpa only [neg, false_or] using extendNeg

end ProofComparison

namespace Receipt

/- Each proposed formula x is satisfiable. rank x is its first successful
   exponent. A finite list of labels can have gaps. -/
variable {α : Type} (rank : α → ℕ) (labels : Finset ℕ)

def improves (x y : α) : Prop :=
  ∃ k ∈ labels, rank x ≤ k ∧ k < rank y

theorem spent {x y : α} (h : improves rank labels x y) :
    ¬ improves rank labels y y ∧
    ∀ z, improves rank labels y z → improves rank labels x z := by
  obtain ⟨k, hk, hx, hy⟩ := h
  constructor
  · rintro ⟨i, _, hi, hj⟩
    omega
  · rintro z ⟨i, hi, u, v⟩
    exact ⟨i, hi, by omega, v⟩

theorem terminal (x : α) :
    (∀ y, ¬ improves rank labels x y) ↔
      ∀ k ∈ labels, (k < rank x ↔ ∃ y, k < rank y) := by
  constructor
  · intro h k hk
    refine ⟨fun u => ⟨x, u⟩, ?_⟩
    rintro ⟨y, hy⟩
    exact lt_of_not_ge (fun hx => h y ⟨k, hk, hx, hy⟩)
  · rintro h y ⟨k, hk, hx, hy⟩
    exact (not_lt_of_ge hx) ((h k hk).mpr ⟨y, hy⟩)

theorem representative [Nonempty α] : ∃ x, ∀ y, ¬ improves rank labels x y := by
  classical
  let missed := labels.filter (fun k => ∃ y, k < rank y)
  by_cases h : missed.Nonempty
  · obtain ⟨_, x, hx⟩ := Finset.mem_filter.mp (missed.max'_mem h)
    refine ⟨x, fun y ⟨k, hk, h₁, h₂⟩ => ?_⟩
    have le : k ≤ missed.max' h :=
      Finset.le_max' missed k (Finset.mem_filter.mpr ⟨hk, y, h₂⟩)
    omega
  · obtain ⟨x⟩ := ‹Nonempty α›
    exact ⟨x, fun y ⟨k, hk, _, hy⟩ => h ⟨k, Finset.mem_filter.mpr ⟨hk, y, hy⟩⟩⟩

/-- At a permanent record the strict tests below it have all occurred,
    and no strict test above it is owed. The converse uses just one label. -/
theorem final_record (q : ℕ → ℕ) (mono : Monotone q) (s : ℕ) :
    (∀ u ≥ s, q u = q s) ↔
      ∀ k, (∃ u, k < q u) → k < q s := by
  constructor
  · rintro h k ⟨u, hu⟩
    rcases le_total s u with le | le
    · rwa [h u le] at hu
    · exact lt_of_lt_of_le hu (mono le)
  · intro h u le
    exact le_antisymm (le_of_not_gt (fun hl => (lt_irrefl (q s)) (h (q s) ⟨u, hl⟩)))
      (mono le)

/-- Only the responses in a single run are constrained. The result counts
    calls, including a possible final echo, not steps within a call. -/
theorem calls (play : ℕ → α)
    (rule : ∀ i, rank (play i) < rank (play (i+1)) ∨
      (play (i+1) = play i ∧ ∀ y, rank y ≤ rank (play i))) (k : ℕ) :
    ∃ i ≤ k, (k < rank (play (i+1)) ∧ ∃ y, k < rank y) ∨
      (play (i+1) = play i ∧ ∀ y, rank y ≤ k) := by
  by_contra missing
  have climb (i : ℕ) (hi : i ≤ k) :
      rank (play i) < rank (play (i+1)) ∧ rank (play (i+1)) ≤ k := by
    have top : rank (play (i+1)) ≤ k := by
      by_contra! above
      exact missing ⟨i, hi, Or.inl ⟨above, play (i+1), above⟩⟩
    rcases rule i with h | ⟨same, final⟩
    · exact ⟨h, top⟩
    · rw [same] at top
      exact (missing ⟨i, hi, Or.inr ⟨same, fun y => (final y).trans top⟩⟩).elim
  have height (i : ℕ) (hi : i ≤ k) : i ≤ rank (play i) := by
    induction i with
    | zero => exact Nat.zero_le _
    | succ i ih =>
      have u := ih (by omega)
      have v := (climb i (by omega)).1
      omega
  have h := height k le_rfl
  obtain ⟨a, b⟩ := climb k le_rfl
  omega

/-- Equal complete handovers have equal continuations. A nondecreasing
    reading cannot change on the resulting cycle, however long it is. -/
theorem cycle {β : Type} (state : ℕ → β) (readout : β → ℕ)
    (closed : ∀ i j, state i = state j → state (i+1) = state (j+1))
    (mono : Monotone (fun i => readout (state i)))
    {i j : ℕ} (before : i < j) (same : state i = state j) :
    ∀ t ≥ i, readout (state t) = readout (state i) := by
  have shifted (d : ℕ) : state (i+d) = state (j+d) := by
    induction d with
    | zero => exact same
    | succ d ih => exact closed _ _ ih
  intro t
  induction t using Nat.strong_induction_on with
  | h t ih =>
    intro ht
    by_cases late : j ≤ t
    · have hp := shifted (t-j)
      rw [show j + (t-j) = t by omega] at hp
      rw [← hp]
      exact ih _ (by omega) (by omega)
    · have upper : readout (state t) ≤ readout (state j) := mono (by omega : t ≤ j)
      rw [← same] at upper
      exact le_antisymm upper (mono ht)

/-- With the public record fixed, n distinct complete handovers require
    at least n distinct private records on any interval of length n. -/
theorem private_records {β : Type} (publicPart : ℕ → α) (hidden : ℕ → β)
    (distinct : Function.Injective (fun i => (publicPart i, hidden i)))
    (s n : ℕ) (fixed : ∀ i < n, publicPart (s+i) = publicPart s)
    (codes : Finset β) (bounded : ∀ i < n, hidden (s+i) ∈ codes) :
    n ≤ codes.card := by
  classical
  let f := fun i => hidden (s+i)
  have inj : Set.InjOn f (Finset.range n : Set ℕ) := by
    intro i hi j hj eq
    have h := distinct (a₁ := s+i) (a₂ := s+j)
      (Prod.ext ((fixed i (Finset.mem_range.mp hi)).trans
        (fixed j (Finset.mem_range.mp hj)).symm) eq)
    omega
  have sub : (Finset.range n).image f ⊆ codes := by
    intro b hb
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hb
    exact bounded i (Finset.mem_range.mp hi)
  have bound := Finset.card_le_card sub
  rwa [Finset.card_image_of_injOn inj, Finset.card_range] at bound

end Receipt

namespace Excursion

variable {β : Type} (step : β → β) (inj : Function.Injective step)
  (state : ℕ → β) (next : ∀ i, state (i+1) = step (state i))

include inj next in
theorem rewind (i d : ℕ) (again : state i = state (i+d)) : state 0 = state d := by
  induction i with
  | zero => simpa using again
  | succ i ih =>
    rw [show i.succ + d = (i+d)+1 by omega, next, next] at again
    exact ih (inj again)

include inj next in
/-- A run with n+1 consecutive visits away uses n away predecessors in
    addition to all the distinct predecessors at home. -/
theorem away_bound (home away : Finset β) (apart : Disjoint home away)
    (depart : ∀ x ∈ home, step x ∈ away) (start : state 0 ∈ home)
    (n : ℕ) (out : ∀ i ≤ n, state (i+1) ∈ away) :
    home.card + n ≤ away.card := by
  classical
  let visit := fun j => state (j+1)
  have distinct (i j : ℕ) (before : i < j) (hj : j < n) : visit i ≠ visit j := by
    intro eq
    have again : state (i+1) = state (i+1+(j-i)) := by
      rw [show i+1+(j-i) = j+1 by omega]
      exact eq
    have restart := rewind step inj state next (i+1) (j-i) again
    have returned := out (j-i-1) (by omega)
    rw [show j-i-1+1 = j-i by omega, ← restart] at returned
    exact Finset.disjoint_left.mp apart start returned
  have unique : Set.InjOn visit (Finset.range n : Set ℕ) := by
    intro i hi j hj eq
    rcases lt_trichotomy i j with h | h | h
    · exact (distinct i j h (Finset.mem_range.mp hj) eq).elim
    · exact h
    · exact (distinct j i h (Finset.mem_range.mp hi) eq.symm).elim
  let visited := (Finset.range n).image visit
  have disj : Disjoint home visited := by
    apply Finset.disjoint_left.mpr
    intro x hx hy
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hy
    exact Finset.disjoint_left.mp apart hx (out i (Nat.le_of_lt (Finset.mem_range.mp hi)))
  have sub : (home ∪ visited).image step ⊆ away := by
    intro x hx
    obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hx
    rcases Finset.mem_union.mp hy with h | h
    · exact depart y h
    · obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp h
      change step (state (i+1)) ∈ away
      rw [← next]
      exact out (i+1) (Finset.mem_range.mp hi)
  have count := Finset.card_le_card sub
  rw [Finset.card_image_of_injective _ inj, Finset.card_union_of_disjoint disj] at count
  have size : visited.card = n := by
    exact (Finset.card_image_of_injOn unique).trans (Finset.card_range n)
  rwa [size] at count

end Excursion

namespace DelayedProof

/-- One fixed clock and orientation. ready n a l includes completion of
    the actual computation. The compiler and finite checks are hypotheses. -/
structure Tests where
  small : ℕ → ℕ → Prop
  large : ℕ → ℕ → Prop
  cost : ℕ → ℕ
  ready : ℕ → ℕ → ℕ → Prop
  missedBy : ℕ → Prop
  sign : Prop
  opposite : Prop
  universal : Prop
  tailProof : ℕ → Prop
  dominates : ∀ n, n ≤ cost n
  increasing : Monotone cost
  extract : ∀ n l, small n l → missedBy l
  discharge : ∀ n l, small n l → sign ∨ ∃ a < l, large n a ∧ ready n a l
  output : ∀ n a l, ready n a l → cost (n+a) < l
  checkLarge : ∀ n l, large n l → missedBy l ∨ opposite
  explode : opposite → ∀ n, ∃ l, large n l
  useMiss : ∀ n b, missedBy b → (∀ l < b, ¬large n l) → ∃ l, large n l
  finish : ∀ n a b d, missedBy b → large n a → b ≤ d →
    (∀ l ≥ d, a < l ∧ ready n a l) → (∀ l < d, ¬small n l) → ∃ l, small n l
  literal : ∀ b, ∃ N, ∀ n ≥ N, ∀ l < b, ¬large n l
  tail : ∀ b N, sign → missedBy b → (∀ n ≥ N, ∀ l < b, ¬large n l) → tailProof N
  cases : ∀ N, tailProof N → (∀ n < N, ∃ l, small n l) → universal
  specialize : universal → ∃ b, ∀ n ≥ b, small n n

variable (r : Tests)

def Tests.Completes : Prop := ∀ n a, ∃ d, ∀ l ≥ d, r.ready n a l
def Tests.miss (t : Tests) : Prop := ∃ b, t.missedBy b

theorem extension_instances (n : ℕ) : (∃ l, r.large n l) ↔ r.miss ∨ r.opposite := by
  constructor
  · rintro ⟨l, p⟩
    exact (r.checkLarge n l p).imp_left (fun h => ⟨l, h⟩)
  · rintro (⟨b, miss⟩ | bad)
    · by_cases early : ∃ l < b, r.large n l
      · obtain ⟨l, _, p⟩ := early
        exact ⟨l, p⟩
      exact r.useMiss n b miss (fun l lt p => early ⟨l, lt, p⟩)
    · exact r.explode bad n

theorem instances (wait : r.Completes) (n : ℕ) : (∃ l, r.small n l) ↔ r.miss := by
  constructor
  · rintro ⟨l, p⟩
    exact ⟨l, r.extract n l p⟩
  · rintro ⟨b, miss⟩
    obtain ⟨a, ha⟩ := (extension_instances r n).mpr (Or.inl ⟨b, miss⟩)
    obtain ⟨t, late⟩ := wait n a
    let d := b + a + t + 1
    by_cases early : ∃ l < d, r.small n l
    · obtain ⟨l, _, p⟩ := early
      exact ⟨l, p⟩
    exact r.finish n a b d miss ha (by omega)
      (fun l _ => ⟨by omega, late l (by omega)⟩) (fun l lt p => early ⟨l, lt, p⟩)

theorem longer (quiet : ¬r.sign) {n l a : ℕ} (proof : r.small n l)
    (least : ∀ b, r.large n b → a ≤ b) : r.cost (n+a) < l := by
  obtain ⟨b, _, hb, h⟩ := (r.discharge n l proof).resolve_left quiet
  exact lt_of_le_of_lt (r.increasing (Nat.add_le_add_left (least b hb) n)) (r.output n b l h)

theorem single_hit {n : ℕ} (hit : r.small n n) : r.sign ∧ r.miss := by
  refine ⟨?_, n, r.extract n n hit⟩
  rcases r.discharge n n hit with yes | ⟨a, _, _, h⟩
  · exact yes
  have dom := r.dominates (n+a)
  have out := r.output n a n h
  omega

theorem three_readings (wait : r.Completes) :
    ((∃ n, r.small n n) ↔ r.sign ∧ r.miss) ∧
    (r.universal ↔ r.sign ∧ r.miss) ∧
    ((∃ b, ∀ n ≥ b, r.small n n) ↔ r.sign ∧ r.miss) := by
  have forward : r.sign ∧ r.miss → r.universal := by
    rintro ⟨sign, b, hb⟩
    obtain ⟨N, noShort⟩ := r.literal b
    exact r.cases N (r.tail b N sign hb noShort) (fun n _ => (instances r wait n).mpr ⟨b, hb⟩)
  have once : (∃ b, ∀ n ≥ b, r.small n n) → ∃ n, r.small n n := by
    rintro ⟨b, hb⟩
    exact ⟨b, hb b le_rfl⟩
  have read : (∃ n, r.small n n) → r.sign ∧ r.miss := by
    rintro ⟨n, p⟩
    exact single_hit r p
  exact ⟨⟨read, once ∘ r.specialize ∘ forward⟩,
    ⟨read ∘ once ∘ r.specialize, forward⟩, ⟨read ∘ once, r.specialize ∘ forward⟩⟩

/-- Once n includes the certificate for a total program g, its value at
    a is among the computations counted at n+a. -/
theorem beats (quiet : ¬r.sign) (g : ℕ → ℕ) {p : ℕ}
    (counted : ∀ m ≥ p, ∀ i ≤ m, g i ≤ r.cost m)
    {n l a : ℕ} (licensed : p ≤ n) (proof : r.small n l)
    (least : ∀ b, r.large n b → a ≤ b) : g a < l :=
  lt_of_le_of_lt (counted (n+a) (by omega) a (by omega)) (longer r quiet proof least)

end DelayedProof

namespace PaymentObserver

/-- For one proposed clock, a denial concerns the output of the observer
    and a veto concerns the eventual display. Both are read from one scan. -/
structure Record where
  count : ℕ → ℕ
  deny : ℕ → ℕ → Prop
  veto : ℕ → ℕ → Prop
  separate : ∀ i s, deny i s → ¬ veto i s

variable (r : Record)

def ready (s : ℕ) : Prop :=
  (∃ u ≤ s, r.deny (r.count s) u) ∧ ¬ ∃ u ≤ s, r.veto (r.count s) u

def prints (i : ℕ) : Prop :=
  ∃ s, r.count s = i ∧ ready r s ∧ ∀ t < s, ¬ ready r t

theorem has_output : (∃ i, prints r i) ↔ ∃ s, ready r s := by
  classical
  constructor
  · rintro ⟨_, s, _, hs, _⟩
    exact ⟨s, hs⟩
  · intro h
    exact ⟨_, Nat.find h, rfl, Nat.find_spec h, fun _ lt => Nat.find_min h lt⟩

/-- A finite display stabilizes even if the search goes on paying. -/
theorem settles (q : ℕ → ℕ) (mono : Monotone q) (j : ℕ) :
    ∃ i ≤ j+1, ∃ n, ∀ s ≥ n, min (q s) (j+1) = i := by
  classical
  let c (s : ℕ) := min (q s) (j+1)
  have existsGap : ∃ d : ℕ, ∃ s, c s + d = j+1 := by
    have le : c 0 ≤ j+1 := min_le_right _ _
    exact ⟨j+1-c 0, 0, by omega⟩
  obtain ⟨n, hn⟩ := Nat.find_spec existsGap
  refine ⟨c n, min_le_right _ _, n, fun s hs => ?_⟩
  have le : c n ≤ c s := min_le_min (mono hs) le_rfl
  have cap : c s ≤ j+1 := min_le_right _ _
  have least : Nat.find existsGap ≤ j+1-c s := Nat.find_min' existsGap ⟨s, by omega⟩
  change c s = c n
  omega

/-- A veto in the finite record and silence so far suffice for an exclusion. -/
theorem veto_excludes (i s : ℕ) (hit : r.veto i s)
    (quiet : ∀ u < s, ¬ ready r u) : ¬ prints r i := by
  rintro ⟨t, eq, fire, _⟩
  rcases lt_or_ge t s with early | late
  · exact quiet t early fire
  · exact fire.2 ⟨s, late, eq.symm ▸ hit⟩

/-- If a denial arrives while its amount is on display, silence requires
    a strictly earlier veto. A stored denial only needs a veto by this tick. -/
theorem live_denial (quiet : ¬ ∃ i, prints r i) (s : ℕ)
    (hit : r.deny (r.count s) s) : ∃ t < s, r.veto (r.count s) t := by
  have v : ∃ t ≤ s, r.veto (r.count s) t := by
    by_contra no
    exact quiet ((has_output r).mpr ⟨s, ⟨s, le_rfl, hit⟩, no⟩)
  obtain ⟨t, ht, hv⟩ := v
  exact ⟨t, lt_of_le_of_ne ht (by rintro rfl; exact r.separate _ _ hit hv), hv⟩

/-- An earlier denial is still available upon reaching the final display.
    Thus a denial of that value forces some output, possibly at an earlier tick. -/
theorem final_denial (i n : ℕ) (last : ∀ s ≥ n, r.count s = i)
    (sound : ∀ s, ¬ r.veto i s) (u : ℕ) (denied : r.deny i u) :
    ∃ k, prints r k := by
  apply (has_output r).mpr
  refine ⟨max n u, ?_⟩
  unfold ready
  rw [last _ (le_max_left n u)]
  exact ⟨⟨u, le_max_right n u, denied⟩, fun ⟨s, _, v⟩ => sound s v⟩

/-- Cap at the smaller run's final count plus one. Any loss at that clock
    gives adjacent final displays, however many further clocks fail. -/
theorem adjacent (q q' : ℕ → ℕ) (mono : Monotone q') (j n : ℕ)
    (last : ∀ s ≥ n, q s = j) (lost : ∃ s, j < q' s) :
    ∃ m, ∀ s ≥ m, min (q s) (j+1) = j ∧ min (q' s) (j+1) = j+1 := by
  obtain ⟨t, ht⟩ := lost
  refine ⟨max n t, fun s hs => ?_⟩
  obtain ⟨hn, hts⟩ := max_le_iff.mp hs
  rw [last s hn]
  exact ⟨min_eq_left (Nat.le_succ _), min_eq_right (ht.trans_le (mono hts))⟩

end PaymentObserver

namespace Envelope

/-- The first gambler stands on delivery. When the second can read the
    forecast he stands if paid earlier or if it predicts disagreement. -/
def accurate (paid a b : Bool) : Prop :=
  a = true ∧ b = (paid || !b)

theorem correct_pair (paid a b : Bool) :
    accurate paid a b ↔ paid = true ∧ a = true ∧ b = true := by
  unfold accurate
  cases paid <;> cases a <;> cases b <;> decide +kernel

/-- The first delivery, if any, and the proof rules used in the note.
    A wrong delivery refutes the fragment. A payment with a quiet prefix
    gives a proof of the joint forecast. -/
structure Scan where
  first : ℕ → Bool → Bool → Prop
  pay : ℕ → Prop
  consistent : Prop
  refute : ∀ s a b p, first s a b → (p = true ↔ ∃ u < s, pay u) →
    ¬ accurate p a b → ¬ consistent
  finish : ∀ u, pay u → (∀ s ≤ u, ∀ a b, ¬ first s a b) →
    ∃ s a b, first s a b
  explode : ¬ consistent → ∃ s a b, first s a b

variable (r : Scan)

theorem delivery (ok : r.consistent) (s : ℕ) (a b : Bool) (h : r.first s a b) :
    (∃ u < s, r.pay u) ∧ a = true ∧ b = true := by
  classical
  let p := decide (∃ u < s, r.pay u)
  have hp : p = true ↔ ∃ u < s, r.pay u := decide_eq_true_iff
  have good : accurate p a b := by
    by_contra bad
    exact r.refute s a b p h hp bad ok
  exact ((correct_pair p a b).mp good).imp_left hp.mp

theorem silence :
    (¬ ∃ s a b, r.first s a b) ↔ r.consistent ∧ ¬ ∃ u, r.pay u := by
  constructor
  · intro quiet
    refine ⟨Classical.byContradiction (fun bad => quiet (r.explode bad)), ?_⟩
    rintro ⟨u, h⟩
    exact quiet (r.finish u h (fun s _ a b hs => quiet ⟨s, a, b, hs⟩))
  · rintro ⟨ok, none⟩ ⟨s, a, b, h⟩
    obtain ⟨u, _, paid⟩ := (delivery r ok s a b h).1
    exact none ⟨u, paid⟩

/-- Fix the questions before extending the record of answers. -/
def pending (questions answers : Finset ℕ) : ℕ := (questions \ answers).card

theorem frozen_list (qs early late : Finset ℕ) (grow : early ⊆ late) :
    pending qs early = pending qs late + (qs ∩ (late \ early)).card := by
  have sub : qs \ late ⊆ qs \ early := by
    intro k hk
    obtain ⟨mem, un⟩ := Finset.mem_sdiff.mp hk
    exact Finset.mem_sdiff.mpr ⟨mem, fun h => un (grow h)⟩
  have diff : (qs \ early) \ (qs \ late) = qs ∩ (late \ early) := by
    ext k
    simp only [Finset.mem_sdiff, Finset.mem_inter]
    tauto
  unfold pending
  rw [Nat.add_comm, ← diff, Finset.card_sdiff_add_card_eq_card sub]

/-- Fix the answers before admitting a single new question. -/
theorem one_question (qs answers : Finset ℕ) (k : ℕ) (fresh : k ∉ qs) :
    pending (insert k qs) answers =
      pending qs answers + if k ∈ answers then 0 else 1 := by
  unfold pending
  by_cases h : k ∈ answers
  · rw [Finset.insert_sdiff_of_mem qs h, if_pos h, Nat.add_zero]
  · rw [Finset.insert_sdiff_of_notMem qs h, Finset.card_insert_of_notMem (by simp [fresh]), if_neg h]

theorem parity_change (qs answers : Finset ℕ) (k : ℕ) (fresh : k ∉ qs) :
    pending (insert k qs) answers % 2 ≠ pending qs answers % 2 ↔ k ∉ answers := by
  rw [one_question qs answers k fresh]
  by_cases answered : k ∈ answers <;> simp [answered]
  omega

end Envelope

namespace Halting

/-- §22g. q is the least proof code attaining the least maximum axiom index. -/
theorem earlier_criterion (proof : ℕ → Prop) (height : ℕ → ℕ) (q : ℕ)
    (valid : proof q) (low : ∀ p, proof p → height q ≤ height p)
    (first : ∀ p, proof p → height p = height q → q ≤ p) (i : ℕ) :
    i < q ↔ ∃ p, proof p ∧ ∀ u ≤ i, proof u → height p < height u := by
  constructor
  · intro hi
    refine ⟨q, valid, fun u hu h => ?_⟩
    exact lt_of_le_of_ne (low u h) (fun eq => hi.not_ge ((first u h eq.symm).trans hu))
  · rintro ⟨p, hp, test⟩
    exact lt_of_not_ge (fun h => (low p hp).not_gt (test q h valid))

/-- Each of the first q clocks fails on its designated graph. -/
theorem changed_graphs {X : Type*} (P : ℕ → X → Bool) (J : X → Bool)
    (graph : ℕ → X) (q : ℕ) (diagonal : ∀ i < q, J (graph i) = !(P i (graph i)))
    (k : ℕ) (works : ∃ i ≤ k, ∀ x, P i x = J x) : q ≤ k := by
  obtain ⟨i, hik, correct⟩ := works
  by_contra h
  have bad := (correct (graph i)).trans (diagonal i (by omega))
  cases e : P i (graph i) <;> simp [e] at bad

/-- §22h. The order is inclusion of the observed sets of halts. Restrict
    the ordered type to realized records. The constructed predicates wait
    for one positive record, or for a later negative record above one. -/
theorem difference_criterion {R : Type*} [Preorder R] (D : R → Prop) :
    (∀ x y z, x ≤ y → y ≤ z → D x → D z → D y) ↔
    ∃ U V : R → Prop, Monotone U ∧ Monotone V ∧ ∀ x, D x ↔ U x ∧ ¬V x := by
  constructor
  · intro convex
    let U := fun x => ∃ a, D a ∧ a ≤ x
    let V := fun x => ∃ b, U b ∧ ¬D b ∧ b ≤ x
    refine ⟨U, V, ?_, ?_, ?_⟩
    · rintro x y h ⟨a, ha, ax⟩
      exact ⟨a, ha, ax.trans h⟩
    · rintro x y h ⟨b, ub, nb, bx⟩
      exact ⟨b, ub, nb, bx.trans h⟩
    · intro x
      constructor
      · intro dx
        refine ⟨⟨x, dx, le_rfl⟩, ?_⟩
        rintro ⟨b, ⟨a, da, ab⟩, nb, bx⟩
        exact nb (convex a b x ab bx da dx)
      · rintro ⟨ux, nv⟩
        by_contra nx
        exact nv ⟨x, ux, nx, le_rfl⟩
  · rintro ⟨U, V, mu, mv, eq⟩ x y z xy yz dx dz
    exact (eq y).mpr ⟨mu xy ((eq x).mp dx).1, fun vy => ((eq z).mp dz).2 (mv yz vy)⟩

/-- Under the equivalence (30i), every race terminates. Once u has
    halted, every terminating stage in the separation case gives a miss.
    miss k l is the bounded search through length l. -/
theorem guarded_search (u v : ℕ → Prop) (miss : ℕ → ℕ → Prop)
    (persists : ∀ s k, s ≤ k → u s → u k)
    (eq : (∀ k, ∃ l, miss k l) ↔ (∃ s, u s) ∧ ¬∃ s, v s) :
    (∀ k, ∃ l, ¬u k ∨ v l ∨ miss k l) ∧
    ((∀ k, ∃ l, miss k l) → ∃ t, u t ∧
      ∀ k ≥ t, ∀ l, (¬u k ∨ v l ∨ miss k l) → miss k l) := by
  constructor
  · intro k
    by_cases uk : u k
    · by_cases halt : ∃ s, v s
      · obtain ⟨s, hs⟩ := halt
        exact ⟨s, Or.inr (Or.inl hs)⟩
      obtain ⟨l, hl⟩ := eq.mpr ⟨⟨k, uk⟩, halt⟩ k
      exact ⟨l, Or.inr (Or.inr hl)⟩
    · exact ⟨0, Or.inl uk⟩
  · intro sep
    obtain ⟨⟨t, ut⟩, nv⟩ := eq.mp sep
    refine ⟨t, ut, ?_⟩
    rintro k tk l (nu | vl | m)
    · exact (nu (persists t k tk ut)).elim
    · exact (nv ⟨l, vl⟩).elim
    · exact m

/-- §22i. The column at time n is the result of a finite simulation. -/
def Settles (seen : ℕ → Bool) (event : Prop) : Prop :=
  ∃ s, ∀ n ≥ s, seen n = true ↔ event

theorem one_column (seen : ℕ → Bool)
    (persists : ∀ a b, a ≤ b → seen a = true → seen b = true) :
    Settles seen (∃ s, seen s = true) := by
  by_cases h : ∃ s, seen s = true
  · obtain ⟨s, hs⟩ := h
    exact ⟨s, fun n sn => ⟨fun _ => ⟨s, hs⟩, fun _ => persists s n sn hs⟩⟩
  · exact ⟨0, fun n _ => ⟨fun hn => ⟨n, hn⟩, fun yes => (h yes).elim⟩⟩

theorem two_columns {u v : ℕ → Bool} {U V : Prop} (hu : Settles u U) (hv : Settles v V) :
    Settles (fun n => u n && !(v n)) (U ∧ ¬V) := by
  obtain ⟨a, ha⟩ := hu
  obtain ⟨b, hb⟩ := hv
  refine ⟨max a b, fun n hn => ?_⟩
  change (u n && !(v n)) = true ↔ (U ∧ ¬V)
  rw [← ha n (by omega), ← hb n (by omega)]
  cases u n <;> cases v n <;> simp

def prediction (positive : Bool) (event : Prop) : Prop :=
  if positive then event else ¬event

/-- True chooses the empty language. False chooses the hard language. -/
def easy (positive seen : Bool) : Bool :=
  if seen then !positive else positive

theorem no_return : ∀ row x y z : Bool,
    (x = true → y = true) → (y = true → z = true) →
    easy row x = easy row z → easy row x = easy row y := by decide +kernel

/-- The first proof costs t steps and the simulations receive n-t steps.
    The finite-change hypothesis states the membership consequence of an
    eventual choice between the two languages. -/
theorem no_first (positive : Bool) (t : ℕ) {seen : ℕ → Bool} {event : Prop}
    (stable : Settles seen event) (member : Prop)
    (finite_change : ∀ (q : Prop) (b : ℕ), (∀ n ≥ b, t ≤ n ∧
      (easy positive (seen (n - t)) = true ↔ q)) → (member ↔ q))
    (claim : member ↔ prediction positive event) : False := by
  obtain ⟨s, hs⟩ := stable
  apply iff_not_self
  refine claim.symm.trans (finite_change _ (t + s) ?_)
  intro n hn
  refine ⟨by omega, ?_⟩
  rw [← hs (n - t) (by omega)]
  cases positive <;> cases seen (n - t) <;> simp [easy, prediction]

/-- A padded disagreement for each clock on the hard language gives an
    eventual bound for the first length showing all errors. -/
theorem eventual_bound {X : Type*} (P : ℕ → X → Bool) (J H : X → Bool)
    (length : X → ℕ) (g : ℕ → ℕ)
    (padding : ∀ k i, i ≤ k → ∃ x, k ≤ length x ∧ length x ≤ g k ∧ P i x ≠ H x)
    (t : ℕ) (tail : ∀ x, t ≤ length x → J x = H x) :
    ∀ k ≥ t, ∀ i ≤ k, ∃ x, length x ≤ g k ∧ P i x ≠ J x := by
  intro k tk i ik
  obtain ⟨x, lo, hi, err⟩ := padding k i ik
  exact ⟨x, hi, by rw [tail x (tk.trans lo)]; exact err⟩

/-- §22k. A bounded simulation supplies an answer or times out. -/
def firstAnswer : List (Option Bool) → Bool
  | [] => false
  | some b :: _ => b
  | none :: rest => firstAnswer rest

theorem firstAnswer_correct (out : List (Option Bool)) (bit : Bool)
    (sound : ∀ b, some b ∈ out → b = bit) (finished : some bit ∈ out) :
    firstAnswer out = bit := by
  induction out with
  | nil => simp at finished
  | cons a rest ih =>
    cases a with
    | some b => exact sound b (by simp)
    | none =>
      exact ih (fun b hb => sound b (List.mem_cons_of_mem _ hb)) (by simpa using finished)

/-- If the bounded simulations can be combined in G, any finite list
    must have a simultaneous timeout in some model. The passage to all
    standard lists at once uses compactness in the paper. -/
theorem finite_timeouts {W : Type*} (bit : W → Bool) (small : (W → Bool) → Prop)
    (exclude : ∀ f, small f → ¬∀ w, f w = bit w) (out : W → List (Option Bool))
    (sound : ∀ w b, some b ∈ out w → b = bit w)
    (combine : small (fun w => firstAnswer (out w))) :
    ∃ w, ∀ b, some b ∉ out w := by
  by_contra none
  apply exclude _ combine
  intro w
  apply firstAnswer_correct _ _ (sound w)
  by_contra absent
  exact none ⟨w, fun b hb => absent ((sound w b hb) ▸ hb)⟩

end Halting

namespace Refutations

/-- Equation (31). A verified assignment gives a short run, and a short run fits the full clock. -/
theorem bounded_run_error (verified short full : Bool)
    (certificate : verified = true → short = true) (withinClock : short = true → full = true) :
    ((!verified) ≠ (!full)) ↔
      (short = true ∧ verified = false) ∨ (full = true ∧ short = false) := by
  cases verified <;> cases short <;> cases full <;> simp_all

/-- On a compiled formula both programs follow the same scan. Elsewhere they return opposite bits. -/
def completion {X Formula : Type} (scan : ℕ → Option Bool) (size : X → ℕ)
    (decode : X → Option Formula) (verified : Formula → Bool) (outside : Bool) (x : X) : Bool :=
  match decode x with
  | none => outside
  | some φ => answer scan size (fun _ => true) (fun _ => !(verified φ)) x

private theorem error_on_literal {X Formula : Type} (scan : ℕ → Option Bool) (size : X → ℕ)
    (decode : X → Option Formula) (sat verified : Formula → Bool) (K : X → Bool)
    (sound : ∀ φ, verified φ = true → sat φ = true)
    (encoded : ∀ x φ, decode x = some φ →
      K x = answer scan size (fun _ => true) (fun _ => !(sat φ)) x) (x : X) :
    (completion scan size decode verified false x ≠ K x ∧
     completion scan size decode verified true x ≠ K x) ↔
      ∃ φ, decode x = some φ ∧ firstSign scan (size x) = some true ∧
        sat φ = true ∧ verified φ = false := by
  cases d : decode x with
  | none => cases K x <;> simp [completion, d]
  | some φ =>
    have hx := encoded x φ d
    cases event : firstSign scan (size x) with
    | none => simp [completion, d, hx, answer, event]
    | some sign =>
      cases sign with
      | false => simp [completion, d, hx, answer, event]
      | true =>
        have success := sound φ
        cases hs : sat φ <;> cases hv : verified φ <;>
          simp_all [completion, answer]

/-- Equation (32), assuming the truth rule on the compiled inputs and arbitrarily long padding. -/
theorem common_error_iff {X Formula : Type} (scan : ℕ → Option Bool) (size : X → ℕ)
    (decode : X → Option Formula) (sat verified : Formula → Bool) (K : X → Bool)
    (sound : ∀ φ, verified φ = true → sat φ = true)
    (encoded : ∀ x φ, decode x = some φ →
      K x = answer scan size (fun _ => true) (fun _ => !(sat φ)) x)
    (padding : ∀ φ n, ∃ x, decode x = some φ ∧ n ≤ size x) :
    (∃ x, completion scan size decode verified false x ≠ K x ∧
          completion scan size decode verified true x ≠ K x) ↔
      (∃ n, firstSign scan n = some true) ∧ (∃ φ, sat φ = true ∧ verified φ = false) := by
  have atInput := error_on_literal scan size decode sat verified K sound encoded
  constructor
  · rintro ⟨x, errors⟩
    obtain ⟨φ, _, event, yes, miss⟩ := (atInput x).mp errors
    exact ⟨⟨size x, event⟩, ⟨φ, yes, miss⟩⟩
  · rintro ⟨⟨t, event⟩, φ, yes, miss⟩
    obtain ⟨x, literal, large⟩ := padding φ t
    exact ⟨x, (atInput x).mpr ⟨φ, literal, firstSign_later event large, yes, miss⟩⟩

/-- Use the oracle on the prescribed family and at finitely many other inputs. -/
def tableReply {X : Type} [DecidableEq X] (inside oracle : X → Bool) (table : List X) (x : X) :
    Bool := if inside x = true ∨ x ∈ table then oracle x else false

/-- Section 29 permits one stored bit to cover an entire recognizable class of queries.
Protect the class of the reported graph as well, even if it was never queried. -/
theorem finite_class_use {X Label : Type} (classOf : X → Label) (inside oracle K : X → Bool)
    (reply : List Label → X → Bool)
    (stored : ∀ t x, inside x = true ∨ classOf x ∈ t → reply t x = oracle x)
    (away : ∀ x, inside x = false → oracle x = K x)
    (asked : X → Prop) (report : (X → Bool) → Option X)
    (replay : ∀ f, (∀ x, asked x → oracle x = f x) → report oracle = report f)
    (cover : ∃ t : List Label, ∀ x, asked x → inside x = false → classOf x ∈ t)
    (error : ∀ t, ∃ x, report (reply t) = some x ∧ reply t x ≠ K x) :
    ∃ x, report oracle = some x ∧ inside x = true ∧ oracle x ≠ K x := by
  obtain ⟨table, covers⟩ := cover
  have agrees (t : List Label) (includes : ∀ c ∈ table, c ∈ t) :
      report oracle = report (reply t) := by
    apply replay
    intro x seen
    have known : inside x = true ∨ classOf x ∈ t := by
      cases h : inside x with
      | true => exact Or.inl rfl
      | false => exact Or.inr (includes _ (covers x seen h))
    exact (stored t x known).symm
  obtain ⟨x, returned, _⟩ := error table
  have reported : report oracle = some x := (agrees table (fun _ h => h)).trans returned
  have again := agrees (classOf x :: table) (fun _ h => List.mem_cons_of_mem _ h)
  obtain ⟨y, returnedAgain, wrong⟩ := error (classOf x :: table)
  have eq : x = y := Option.some.inj (reported.symm.trans (again.trans returnedAgain))
  subst y
  have fixed := stored (classOf x :: table) x (Or.inr (by simp))
  have miss : oracle x ≠ K x := fixed ▸ wrong
  have inFamily : inside x = true := by
    cases h : inside x with
    | false => exact (miss (away x h)).elim
    | true => rfl
  exact ⟨x, reported, inFamily, miss⟩

/-- The individual-graph table of §25 has one label per graph. -/
theorem finite_use {X : Type} [DecidableEq X] (inside oracle K : X → Bool)
    (away : ∀ x, inside x = false → oracle x = K x)
    (asked : X → Prop) (report : (X → Bool) → Option X)
    (replay : ∀ reply, (∀ x, asked x → oracle x = reply x) → report oracle = report reply)
    (cover : ∃ table : List X, ∀ x, asked x → inside x = false → x ∈ table)
    (error : ∀ table : List X, ∃ x, report (tableReply inside oracle table) = some x ∧
                                     tableReply inside oracle table x ≠ K x) :
    ∃ x, report oracle = some x ∧ inside x = true ∧ oracle x ≠ K x :=
  finite_class_use id inside oracle K (tableReply inside oracle)
    (fun t x h => if_pos (show inside x = true ∨ x ∈ t from h)) away asked report replay cover error

/-- The delayed solver stops giving assignments from the first length that sees a halt. -/
def delayedCheck {Formula : Type} (size : Formula → ℕ) (checked : Formula → Bool)
    (halt : ℕ) (φ : Formula) : Bool := if halt ≤ size φ then false else checked φ

/-- The extraction in (34) after the program p(p) has supplied a halt beyond the bound.
The hypothesis bounds finite first misses only, so a long satisfiable formula is used first. -/
theorem bounded_first_miss {Formula Assignment : Type} (size : Formula → ℕ)
    (satisfies : Formula → Assignment → Prop) (checked : Formula → Bool) (bound halt : ℕ)
    (late : bound < halt) (long : ∀ n, ∃ φ a, n ≤ size φ ∧ satisfies φ a)
    (finiteBound : (∃ φ a, satisfies φ a ∧ delayedCheck size checked halt φ = false) →
      ∃ φ a, size φ ≤ bound ∧ satisfies φ a ∧ delayedCheck size checked halt φ = false) :
    ∃ φ a, size φ ≤ bound ∧ satisfies φ a ∧ checked φ = false := by
  obtain ⟨φ, a, reached, valid⟩ := long halt
  obtain ⟨ψ, c, small, witness, miss⟩ :=
    finiteBound ⟨φ, a, valid, by simp [delayedCheck, reached]⟩
  have before : ¬halt ≤ size ψ := Nat.not_le_of_lt (lt_of_le_of_lt small late)
  exact ⟨ψ, c, small, witness, by simpa [delayedCheck, before] using miss⟩

end Refutations

namespace HarmonicErrors

/-- Equation (36), with a true bit for an error and a count in the natural numbers. -/
theorem parity_and_count (left right truth : Bool) :
    Bool.xor (Bool.xor left truth) (Bool.xor right truth) = Bool.xor left right ∧
    (Bool.xor left truth).toNat + (Bool.xor right truth).toNat =
      (Bool.xor left right).toNat + 2 * ((Bool.xor left truth) && (Bool.xor right truth)).toNat := by
  cases left <;> cases right <;> cases truth <;> decide

/-- The rounds assigned to length k are precisely the odd multiples of 2^k. -/
def pays (miss : ℕ → Prop) (n : ℕ) : Prop := ∃ k j : ℕ, miss k ∧ n = (2 * j + 1) * 2 ^ k

theorem first_payment (miss : ℕ → Prop) (b : ℕ) (first : miss b) (before : ∀ k < b, ¬miss k) :
    pays miss (2 ^ b) ∧ ∀ n, pays miss n → 2 ^ b ≤ n := by
  refine ⟨⟨b, 0, first, by simp⟩, ?_⟩
  rintro n ⟨k, j, hit, rfl⟩
  have hb : b ≤ k := Nat.le_of_not_gt (fun lt => before k lt hit)
  calc
    2 ^ b ≤ 2 ^ k := Nat.pow_le_pow_right (by decide) hb
    _ = 1 * 2 ^ k := by simp
    _ ≤ (2 * j + 1) * 2 ^ k := Nat.mul_le_mul_right _ (by omega)

end HarmonicErrors

namespace LengthTests

/-- A continuation of length b - j distinguishes each pair of states up to the first mark. -/
theorem states_before_first_mark {Q : Type} (state : ℕ → Q) (step : Q → Q) (mark : Q → Bool)
    (advance : ∀ n, state (n + 1) = step (state n)) {b : ℕ}
    (hit : mark (state b) = true) (before : ∀ k < b, mark (state k) = false)
    {i j : ℕ} (ij : i < j) (jb : j ≤ b) : state i ≠ state j := by
  intro same
  have follows (r : ℕ) : state (i + r) = state (j + r) := by
    induction r with
    | zero => simpa using same
    | succ r ih =>
      rw [Nat.add_succ, Nat.add_succ, advance (i + r), advance (j + r), ih]
  have different := congrArg mark (follows (b - j))
  have atHit : j + (b - j) = b := by omega
  rw [atHit, hit, before _ (by omega)] at different
  contradiction

/-- The counter capped at b stays in 0,...,b and first reaches b at time b. -/
theorem capped_counter (b k : ℕ) :
    min k b ≤ b ∧ min (k + 1) b = min (min k b + 1) b ∧ (min k b = b ↔ b ≤ k) := by
  omega

/-- Two distinct unit prefixes with the same response row expose a wrong distinguished bit. -/
theorem index_collision {n : ℕ} (row : (Fin n → Bool) → Fin n → Bool) {u v : Fin n → Bool}
    (different : u ≠ v) (same : row u = row v) :
    ∃ j, row u j ≠ u j ∨ row v j ≠ v j := by
  by_contra! allCorrect
  apply different
  funext j
  obtain ⟨left, right⟩ := allCorrect j
  exact left.symm.trans ((congrFun same j).trans right)

/-- Test a count s on a delayed solver with first miss b. In the second case each
pair i < j ≤ s has a common continuation distinguishing the two length tests. -/
theorem test_state_count (delayed original : ℕ → Prop) {s b : ℕ}
    (first : delayed b) (before : ∀ k < b, ¬ delayed k)
    (agree : ∀ k < s, delayed k ↔ original k) :
    (∃ k < s, original k) ∨
      (s ≤ b ∧ ∀ i j, i < j → j ≤ s →
        ¬ delayed (i + (b - j)) ∧ delayed (j + (b - j))) := by
  by_cases early : b < s
  · exact Or.inl ⟨b, early, (agree b early).mp first⟩
  · refine Or.inr ⟨by omega, ?_⟩
    intro i j ij js
    refine ⟨before _ (by omega), ?_⟩
    rw [show j + (b - j) = b by omega]
    exact first

/-- A length-decreasing transfer for the same solver excludes the second return of §33. -/
theorem below_bound_of_descent (miss : ℕ → Prop) {s b : ℕ}
    (first : miss b) (before : ∀ k < b, ¬ miss k)
    (descend : ∀ k, s ≤ k → miss k → ∃ j < k, miss j) : b < s := by
  by_contra! late
  obtain ⟨j, earlier, hit⟩ := descend b late first
  exact before j earlier hit

end LengthTests

namespace FirstCopy

/-- The gate formula gives either the solver's own miss or a decoded one. -/
theorem choose_start {X : Type} (sat hit : X → Prop) (size : X → ℕ)
    (m : ℕ) (q : X) (long : m ≤ size q)
    (gates : sat q ↔ ∃ x, size x = m ∧ sat x ∧ ¬hit x) (sound : hit q → sat q) :
    ∃ d, m ≤ size d ∧ ¬hit d ∧ (sat d ↔ sat q) := by
  by_cases done : hit q
  · obtain ⟨x, len, yes, no⟩ := gates.mp (sound done)
    exact ⟨x, len.ge, no, iff_of_true yes (sound done)⟩
  · exact ⟨q, long, done, Iff.rfl⟩

/-- Keeping all earlier successes gives one change precisely on the positive rows. -/
theorem unique_change (hit : ℕ → Prop) (lo hi : ℕ) (start : ¬hit lo) (bounds : lo ≤ hi)
    (keep : ∀ i, hit i → hit (i + 1)) :
    hit hi ↔ ∃! i, lo ≤ i ∧ i < hi ∧ ¬hit i ∧ hit (i + 1) := by
  have carry : ∀ {i j : ℕ}, i ≤ j → hit i → hit j := by
    intro i j le h
    induction le with
    | refl => exact h
    | step _ ih => exact keep _ ih
  constructor
  · intro last
    have change : ∃ i, lo ≤ i ∧ i < hi ∧ ¬hit i ∧ hit (i + 1) := by
      induction bounds with
      | refl => exact (start last).elim
      | @step j le ih =>
        by_cases prev : hit j
        · obtain ⟨i, a, b, c, d⟩ := ih prev
          exact ⟨i, a, by omega, c, d⟩
        · exact ⟨j, le, Nat.lt_succ_self _, prev, last⟩
    obtain ⟨i, entry⟩ := change
    refine ⟨i, entry, ?_⟩
    rintro j ⟨_, _, before, after⟩
    rcases lt_trichotomy j i with left | eq | right
    · exact (entry.2.2.1 (carry left after)).elim
    · exact eq
    · exact (before (carry right entry.2.2.2)).elim
  · rintro ⟨i, ⟨_, lt, _, after⟩, _⟩
    exact carry lt after

/-- The witness obtained at the change verifies on the shorter, failed input. -/
theorem transfer {X Y : Type} (pad : X → X) (project : X → Y → Y)
    (valid : X → Y → Prop) (raw enlarged : X → Prop)
    (lift : ∀ x a, valid (pad x) a → valid x (project x a))
    (keep : ∀ x, raw x → enlarged x)
    (success : ∀ x, enlarged x → ∃ a, valid x a)
    (d : X) (before : ¬enlarged d) (after : enlarged (pad d)) :
    ¬raw d ∧ ∃ a, valid (pad d) a ∧ valid d (project d a) := by
  obtain ⟨a, yes⟩ := success _ after
  exact ⟨fun h => before (keep _ h), a, yes, lift _ _ yes⟩

end FirstCopy

namespace ParityQuestions

/-- With a witness for the first two replies, their sum is the only possible third reply. -/
theorem third_bit {X : Type} (p q : X → Bool) (a b c : Bool)
    (pair : ∃ x, p x = a ∧ q x = b) :
    (∃ x, p x = a ∧ q x = b ∧ (p x ^^ q x) = c) ↔ (a ^^ b) = c := by
  constructor
  · rintro ⟨x, rfl, rfl, h⟩
    exact h
  · obtain ⟨x, h, k⟩ := pair
    exact fun sum => ⟨x, h, k, by rw [h, k, sum]⟩

/-- A fixed first input leaves an affine function of the second input. -/
theorem gate_pair (g : Bool → Bool → Bool) (a b c : Bool)
    (agree : ∀ s : Bool, ∃ x y, x = a ∧ (g x y ^^ (s && y)) = (c ^^ (s && b))) :
    g a b = c := by
  let slope := g a false ^^ g a true
  have line (z : Bool) : (g a z ^^ (slope && z)) = g a false := by
    cases z <;> cases l : g a false <;> cases h : g a true <;> simp [slope, l, h]
  obtain ⟨x, y, rfl, eq⟩ := agree slope
  have same := (line b).trans ((line y).symm.trans eq)
  exact Bool.xor_left_inj.mp same

end ParityQuestions

namespace Sampling

/-- The unfinished strings after two tosses, with the strict bound when one suffices. -/
theorem second_toss {a j s u : ℕ} (target : j ≤ s)
    (capacity : 1 + 2 * (a + (s - j)) ≤ u * (2 * s))
    (narrow : 1 + 2 * (a + (s - j)) ≤ 2 * s → u < 2) :
    j ≤ a ↔ 2 ≤ u := by
  constructor
  · intro yes
    by_contra small
    have h : u * (2 * s) ≤ 1 * (2 * s) :=
      Nat.mul_le_mul_right _ (by omega)
    omega
  · intro wide
    by_contra no
    have h := narrow (by omega)
    omega

/-- Use the subtype of valid words. The distinguished word is always present. -/
theorem first_two {W : Type} (base : W) (L : ℕ) (f : W → ℕ) (g : ℕ → Option W)
    (encode : ∀ x, f x < L ∧ g (f x) = some x)
    (decode : ∀ i x, i < L → g i = some x → f x = i)
    (occupied : ∀ i, 2 * i < L → ∃ x, g i = some x) :
    (∃ x, x ≠ base) ↔ ∃ i x, i < 2 ∧ i < L ∧ g i = some x ∧ x ≠ base := by
  constructor
  · rintro ⟨x, hx⟩
    by_cases small : L ≤ 2
    · obtain ⟨lt, eq⟩ := encode x
      exact ⟨f x, x, by omega, lt, eq, hx⟩
    obtain ⟨y, hy⟩ := occupied 0 (by omega)
    by_cases first : y = base
    · obtain ⟨z, hz⟩ := occupied 1 (by omega)
      refine ⟨1, z, by decide, by omega, hz, ?_⟩
      intro second
      have h := decode 0 y (by omega) hy
      have k := decode 1 z (by omega) hz
      rw [first] at h
      rw [second] at k
      omega
    · exact ⟨0, y, by decide, by omega, hy, first⟩
  · rintro ⟨_, x, _, _, _, hx⟩
    exact ⟨x, hx⟩

/-- Numbers of toss vertices, blanks and other leaves in a finite tree.
    A branch is allowed to make a redundant toss. -/
inductive Totals : ℕ → ℕ → ℕ → Prop
  | blank : Totals 0 1 0
  | word : Totals 0 0 1
  | toss {i b w j c v : ℕ} : Totals i b w → Totals j c v →
      Totals (i + j + 1) (b + c) (w + v)

theorem Totals.leaves {i b w : ℕ} (t : Totals i b w) : b + w = i + 1 := by
  induction t <;> omega

theorem extra_blanks {i j b c k : ℕ} (actual : Totals i b k) (best : Totals j c k) :
    b + j = c + i := by
  have := actual.leaves
  have := best.leaves
  omega

theorem few_blanks {i j b c w k p e : ℕ} (actual : Totals i b w) (best : Totals j c k)
    (missing : k ≤ w + e) (budget : i ≤ j + p) : b ≤ c + p + e := by
  have := actual.leaves
  have := best.leaves
  omega

/-- At the last level the two successor counts are the actual and prescribed
    numbers of nonblank leaves. At earlier levels they are unfinished counts. -/
theorem many_leaves {u v next ideal p b : ℕ} (digits : 2 * v ≤ ideal + 1)
    (survive : ideal ≤ next + 2 * b)
    (listed : next + (2 * p + 2 * b + 4) ≤ 2 * u) : v + p + 2 ≤ u := by
  omega

/-- The precision in §§32s–32t before division by the multiplicity of each input. -/
theorem estimate_bound {u v H k e p : ℚ} (block : 2 ≤ H) (error : 0 ≤ e) (small : 2 * e ≤ 1)
    (capacity : k ≤ H * v) (rounding : H * v < k + H)
    (excess : v + p + 2 ≤ u) (width : u ≤ (1 + e) * v + p) :
    k ≤ H * (u - p - 2) ∧ H * (u - p - 2) - 1 ≤ (1 + e) * (k - 1) := by
  have nonneg : 0 ≤ H := by linarith
  constructor
  · exact capacity.trans (mul_le_mul_of_nonneg_left (by linarith) nonneg)
  · have room : 0 ≤ (1 - e) * (H - 2) :=
      mul_nonneg (by linarith) (by linarith)
    have hi := mul_le_mul_of_nonneg_left width nonneg
    have hi' := mul_lt_mul_of_pos_left rounding (show 0 < 1 + e by linarith)
    linarith only [hi, hi', room, small]

end Sampling

namespace ReducedInput

/-- The verified output of the two calls in (41), after a halt at step h. -/
def checked {X : Type} (core : X → X) (size : X → ℕ) (raw : X → Bool) (h : ℕ) (x : X) :
    Bool := if h ≤ size (core x) then false else raw x || raw (core x)

theorem miss_on_core {X : Type} (core : X → X) (size : X → ℕ) (raw : X → Bool)
    (idem : ∀ x, core (core x) = core x) {h : ℕ} {x : X}
    (miss : checked core size raw h x = false) :
    checked core size raw h (core x) = false := by
  by_cases late : h ≤ size (core x)
  · simp [checked, idem, late]
  · simp [checked, late] at miss
    simp [checked, idem, late, miss.2]

theorem first_miss_is_fixed {X : Type} (core : X → X) (size : X → ℕ) (raw : X → Bool)
    (sat : X → Prop) (idem : ∀ x, core (core x) = core x)
    (project : ∀ x, sat x → sat (core x)) (shrink : ∀ x, core x ≠ x → size (core x) < size x)
    {h : ℕ} {x : X} (yes : sat x) (miss : checked core size raw h x = false)
    (least : ∀ y, sat y → checked core size raw h y = false → size x ≤ size y) : core x = x := by
  by_contra different
  exact (Nat.not_le_of_lt (shrink x different))
    (least (core x) (project x yes) (miss_on_core core size raw idem miss))

theorem raw_miss_below_gate {X : Type} (core : X → X) (size : X → ℕ) (raw : X → Bool)
    {h : ℕ} {x : X} (early : size (core x) < h) (miss : checked core size raw h x = false) :
    raw x = false ∧ raw (core x) = false := by
  simpa [checked, Nat.not_le_of_lt early] using miss

end ReducedInput

namespace SignedPath

/-- The list of values after departure, obtained from the edge signs. -/
def values (x : Bool) : List Bool → List Bool
  | [] => []
  | e :: es => (Bool.xor x e) :: values (Bool.xor x e) es

/-- A printed assignment determines the sign on every traversed edge. -/
def signs (x : Bool) : List Bool → List Bool
  | [] => []
  | y :: ys => (Bool.xor x y) :: signs y ys

theorem read_after_fill (es : List Bool) (x : Bool) : signs x (values x es) = es := by
  induction es generalizing x with
  | nil => rfl
  | cons e es ih => cases x <;> cases e <;> simp [values, signs, ih]

theorem fill_after_read (ys : List Bool) (x : Bool) : values x (signs x ys) = ys := by
  induction ys generalizing x with
  | nil => rfl
  | cons y ys ih => cases x <;> cases y <;> simp [values, signs, ih]

theorem distinct_histories {es fs : List Bool} (different : es ≠ fs) (x : Bool) :
    values x es ≠ values x fs := by
  intro same
  exact different (by simpa [read_after_fill] using congrArg (signs x) same)

end SignedPath

namespace TrialWeights

/-- With integer weights, keep misses at their weight and double successes. -/
theorem one_round (missed solved : ℕ) (majority : solved ≤ missed) :
    2 * (missed + 2 * solved) ≤ 3 * (missed + solved) := by omega

theorem total_after (total : ℕ → ℕ) (step : ∀ n, 2 * total (n + 1) ≤ 3 * total n) (r : ℕ) :
    2 ^ r * total r ≤ 3 ^ r * total 0 := by
  induction r with
  | zero => simp
  | succ n ih =>
    calc
      2 ^ (n + 1) * total (n + 1) = 2 ^ n * (2 * total (n + 1)) := by rw [pow_succ]; ac_rfl
      _ ≤ 2 ^ n * (3 * total n) := Nat.mul_le_mul_left _ (step n)
      _ = 3 * (2 ^ n * total n) := by ac_rfl
      _ ≤ 3 * (3 ^ n * total 0) := Nat.mul_le_mul_left _ ih
      _ = 3 ^ (n + 1) * total 0 := by rw [pow_succ]; ac_rfl

theorem eight_rounds : 8 * 3 ^ 8 < (4 : ℕ) ^ 8 := by decide

end TrialWeights

namespace ForcedChoice

/-- A restriction path from a satisfiable root to a false leaf loses a solution at a step. -/
theorem first_loss (alive : ℕ → Prop) (root : alive 0) {n : ℕ} (leaf : ¬alive n) :
    ∃ i < n, alive i ∧ ¬alive (i + 1) := by
  induction n with
  | zero => exact (leaf root).elim
  | succ n ih =>
    by_cases live : alive n
    · exact ⟨n, Nat.lt_succ_self n, live, leaf⟩
    · obtain ⟨i, hi, before, after⟩ := ih live
      exact ⟨i, Nat.lt_trans hi (Nat.lt_succ_self n), before, after⟩

theorem other_bit_extends (viable : Bool → Prop) (someBit : ∃ b, viable b)
    (chosen : Bool) (lost : ¬viable chosen) : viable (!chosen) := by
  obtain ⟨b, hb⟩ := someBit
  cases chosen <;> cases b <;> simp_all

/-- The first checked bit from either of the two complete formulas, with zero as fallback. -/
def pick (left right : Option Bool) : Bool :=
  match left with
  | some b => b
  | none => right.getD false

theorem loss_after_both_calls (viable : Bool → Prop) (left right : Option Bool)
    (validLeft : ∀ b, left = some b → viable b)
    (validRight : ∀ b, right = some b → viable b)
    (lost : ¬viable (pick left right)) : left = none ∧ right = none := by
  cases left with
  | some b => exact (lost (validLeft b rfl)).elim
  | none =>
    cases right with
    | some b => exact (lost (validRight b rfl)).elim
    | none => exact ⟨rfl, rfl⟩

theorem paired_error (chosen forced mask : Bool) :
    (Bool.xor chosen mask ≠ Bool.xor forced mask) ↔ chosen ≠ forced := by
  cases chosen <;> cases forced <;> cases mask <;> decide

end ForcedChoice

namespace EdgeChoice

variable {Edge : Type*}

/-- A sound acceptance test that accepts every bare witness has the same upward closure. -/
theorem upward_closure (bare accepts : Finset Edge → Prop)
    (acceptsBare : ∀ U, bare U → accepts U)
    (sound : ∀ H, accepts H → ∃ U, bare U ∧ U ⊆ H) (G : Finset Edge) :
    (∃ H, H ⊆ G ∧ accepts H) ↔ ∃ U, bare U ∧ U ⊆ G := by
  constructor
  · rintro ⟨H, sub, yes⟩
    obtain ⟨U, witness, inside⟩ := sound H yes
    exact ⟨U, witness, inside.trans sub⟩
  · rintro ⟨U, witness, sub⟩
    exact ⟨U, sub, acceptsBare U witness⟩

/-- A lost acceptance along a finite extension occurs at one new edge. -/
theorem added_edge_loss [DecidableEq Edge] (accepts : Finset Edge → Prop) (H extra : Finset Edge)
    (start : accepts H) (finish : ¬accepts (H ∪ extra)) :
    ∃ G, H ⊆ G ∧ G ⊆ H ∪ extra ∧
      ∃ e ∈ extra, e ∉ G ∧ accepts G ∧ ¬accepts (insert e G) := by
  classical
  induction extra using Finset.induction_on with
  | empty => exact (finish (by simpa using start)).elim
  | @insert e rest _ ih =>
    have last : H ∪ insert e rest = insert e (H ∪ rest) := by
      ext x
      simp
    have sub : H ∪ rest ⊆ H ∪ insert e rest := last ▸ Finset.subset_insert _ _
    by_cases before : accepts (H ∪ rest)
    · have lost : ¬accepts (insert e (H ∪ rest)) := last ▸ finish
      have absent : e ∉ H ∪ rest := by
        intro present
        exact lost (by simpa [Finset.insert_eq_of_mem present] using before)
      exact ⟨H ∪ rest, Finset.subset_union_left, sub, e, Finset.mem_insert_self ..,
        absent, before, lost⟩
    · obtain ⟨G, left, right, f, mem, fresh, yes, no⟩ := ih before
      exact ⟨G, left, right.trans sub, f, Finset.mem_insert_of_mem mem, fresh, yes, no⟩

end EdgeChoice

namespace VertexChoice

/-- A vertex-minimal positive test containing a witness consists of that witness
    if every induced subgraph retaining the witness still passes the test. -/
theorem terminal_witness {V : Type*} [DecidableEq V] (passes : Finset V → Prop)
    (J U : Finset V) (inside : U ⊆ J)
    (keeps : ∀ A, U ⊆ A → A ⊆ J → passes A)
    (terminal : ∀ v ∈ J, ¬passes (J.erase v)) : J = U := by
  apply Finset.Subset.antisymm ?_ inside
  intro v hv
  by_contra outside
  have retained : U ⊆ J.erase v := by
    intro w hw
    exact Finset.mem_erase.mpr ⟨fun eq => outside (eq ▸ hw), inside hw⟩
  exact terminal v hv (keeps _ retained (Finset.erase_subset v J))

end VertexChoice

namespace LastPayment

/-- Tickets 1 through N. Those above the cap leave at tick zero. -/
def seated (N t i : ℕ) : Finset ℕ :=
  (Finset.Icc 1 N).filter fun j => j ≤ t ∧ i ≤ j

theorem count {N t i : ℕ} (cap : t ≤ N) (paid : 1 ≤ i) :
    (seated N t i).card = t + 1 - i := by
  have h : seated N t i = Finset.Icc i t := by
    ext j
    simp only [seated, Finset.mem_filter, Finset.mem_Icc]
    omega
  rw [h, Nat.card_Icc]

/-- The two counts are taken at payment i and immediately after it.
    At the last payment m the second count is the number who stay for ever. -/
theorem common_error {N t m i : ℕ} (cap : t ≤ N) (last : m ≤ t)
    (paid : 1 ≤ i) (early : i ≤ m) :
    (seated N t i).card = (seated N t (i+1)).card + 1 ∧
    (seated N t i).card - (seated N t m).card = m-i ∧
    (seated N t (i+1)).card - (seated N t (m+1)).card = m-i ∧
    (seated N t m).card + (seated N t (m+1)).card = 2*(t-m)+1 := by
  rw [count cap paid, count cap (show 1 ≤ i+1 by omega),
    count cap (show 1 ≤ m by omega), count cap (show 1 ≤ m+1 by omega)]
  omega

/-- Split each toss string just after payment q. Survivors have a forced
    prefix and an arbitrary suffix. -/
def survivors (q d : ℕ) :=
  {w : (Fin q → Bool) × (Fin d → Bool) // ∀ j, w.1 j = false}

def tails (q d : ℕ) : survivors q d ≃ (Fin d → Bool) where
  toFun w := w.val.2
  invFun x := ⟨(fun _ => false, x), fun _ => rfl⟩
  left_inv w := by
    apply Subtype.ext
    exact Prod.ext (funext fun i => (w.property i).symm) rfl
  right_inv _ := rfl

instance (q d : ℕ) : Fintype (survivors q d) :=
  Fintype.ofEquiv _ (tails q d).symm

/-- After q tails, a surviving string is determined by its remaining k-q bits.
    Count in units of the single all-tails string. -/
theorem threshold (k q r : ℕ) :
    (Fintype.card (survivors q (k-q)) < 2^(r+1) ↔ k ≤ q+r) ∧
    (Fintype.card (survivors q (k-q)) = 2 ↔ k = q+1) := by
  rw [Fintype.card_congr (tails q (k-q)), Fintype.card_fun, Fintype.card_bool, Fintype.card_fin,
    Nat.pow_lt_pow_iff_right (by decide : 1 < 2)]
  have inj := (pow_right_strictMono₀ (by decide : (1 : ℕ) < 2)).injective
  have h : (2:ℕ)^(k-q) = 2 ↔ k-q = 1 := by
    simpa using (@Function.Injective.eq_iff _ _ _ inj (k-q) 1)
  rw [h]
  omega

end LastPayment

namespace Excursion

def alternating : ℕ → List ℕ
  | 0 => []
  | m+1 => 1 :: 2 :: alternating m

def paired : List ℕ → List ℕ
  | [] => []
  | x::xs => 0 :: x :: paired xs

theorem alternating_counts (m : ℕ) :
    (alternating m).length = 2*m ∧ (alternating m).count 0 = 0 ∧
    (alternating m).count 1 = m ∧ (alternating m).count 2 = m ∧
    (alternating m).IsChain (· ≠ ·) := by
  induction m with
  | zero => simp [alternating]
  | succ m ih =>
    have first : ∀ y ∈ (alternating m).head?, 2 ≠ y := by
      cases m <;> simp [alternating]
    have tail := ih.2.2.2.2.cons (x := 2) first
    simp only [alternating, List.length_cons, List.count_cons, ih.1, ih.2.1, ih.2.2.1,
      ih.2.2.2.1, List.isChain_cons_cons, tail]
    simp_all; omega

theorem paired_counts (b : List ℕ) :
    (paired b).count 0 = b.length + b.count 0 ∧
    (paired b).count 1 = b.count 1 ∧ (paired b).count 2 = b.count 2 := by
  induction b with
  | nil => simp [paired]
  | cons x xs ih =>
    simp [paired, List.count_cons, ih.1, ih.2.1, ih.2.2]
    omega

theorem paired_chain (b : List ℕ) (away : b.count 0 = 0) :
    ((paired b) ++ [0]).IsChain (· ≠ ·) := by
  induction b with
  | nil => simp [paired]
  | cons x xs ih =>
    have nz : x ≠ 0 := by rintro rfl; simp at away
    simp [nz] at away
    apply List.IsChain.cons_cons nz.symm
    apply (ih away).cons
    cases xs <;> simp [paired, nz]

/-- A cycle of labelled positions. The extra zero at the end of the chain
    is the closing visit and is excluded from all state counts. -/
theorem sharp_cycle (h m : ℕ) (home : 1 ≤ h) (room : h ≤ 2*m) :
    ∃ a b : List ℕ, a.length = 2*m-h+1 ∧ a.head? = some 1 ∧ a.count 0 = 0 ∧
      (paired b ++ [0]).head? = some 0 ∧
      let w := 0 :: (a ++ paired b)
      w.count 0 = h ∧ w.count 1 = m ∧ w.count 2 = m ∧
      (w ++ [0]).IsChain (· ≠ ·) := by
  let n := 2*m-h+1
  let a := (alternating m).take n
  let b := (alternating m).drop n
  have ab : a ++ b = alternating m := List.take_append_drop _ _
  obtain ⟨len, zero, one, two, chain⟩ := alternating_counts m
  have size : a.length = n := by
    unfold a; rw [List.length_take, len, min_eq_left (by unfold n; omega)]
  have first : a.head? = some 1 := by
    cases m with
    | zero => omega
    | succ m => simp [a, n, alternating]
  have main := chain.take n
  rw [← ab, List.length_append] at len
  rw [← ab, List.count_append] at zero one two
  have no : b.count 0 = 0 := by omega
  have back : (paired b ++ [0]).head? = some 0 := by cases b <;> simp [paired]
  obtain ⟨h0, h1, h2⟩ := paired_counts b
  refine ⟨a,b,size,first,by omega,back,?_⟩
  dsimp only
  refine ⟨?_,?_,?_,?_⟩
  · simp [h0]; unfold n at size; omega
  · simp [h1, one]
  · simp [h2, two]
  rw [List.cons_append, List.append_assoc]
  apply List.IsChain.cons
  · apply List.IsChain.append main (paired_chain b no)
    intro x hx y hy
    simp [back] at hy
    subst y
    intro eq
    subst x
    change a.getLast? = some 0 at hx
    obtain ⟨l,hl⟩ := List.getLast?_eq_some_iff.mp hx
    rw [hl, List.count_append] at zero
    simp at zero
  · simp [List.head?_append, first]

end Excursion

namespace DelayedProof

/-- Read the unrestricted column without assuming that the estimate arrives.
    Reaching allowance n requires completing every estimate through n.
    A cofinal set of actual proofs already suffices. -/
theorem unrestricted (r : Tests) (quiet : ¬r.sign) (miss : r.miss)
    (halts : ℕ → Prop)
    (needs : ∀ n a l, r.ready n a l → ∀ i ≤ n+a, halts i)
    (runs : (∀ i, halts i) → r.Completes) :
    ((∀ n, ∃ l, r.small n l) ↔ ∀ i, halts i) ∧
    ((∀ m, ∃ n ≥ m, ∃ l, r.small n l) ↔ ∀ i, halts i) := by
  have cofinal : (∀ n, ∃ l, r.small n l) → ∀ m, ∃ n ≥ m, ∃ l, r.small n l :=
    fun allProofs m => ⟨m, le_rfl, allProofs m⟩
  have complete : (∀ i, halts i) → ∀ n, ∃ l, r.small n l :=
    fun total n => (instances r (runs total) n).mpr miss
  have total : (∀ m, ∃ n ≥ m, ∃ l, r.small n l) → ∀ i, halts i := by
    intro often i
    obtain ⟨n, le, l, proof⟩ := often i
    obtain ⟨a, _, _, ready⟩ := (r.discharge n l proof).resolve_left quiet
    exact needs n a l ready i (by omega)
  exact ⟨⟨total ∘ cofinal, complete⟩, ⟨total, cofinal ∘ complete⟩⟩

end DelayedProof

namespace DelayedProof

/-- The shortest extension proof fixes the last computation required. -/
theorem at_index (r : Tests) (quiet : ¬r.sign) (miss : r.miss)
    (halts : ℕ → Prop) (n a : ℕ)
    (proof : r.large n a) (least : ∀ b, r.large n b → a ≤ b)
    (needs : ∀ b l, r.ready n b l → ∀ i ≤ n+b, halts i)
    (runs : (∀ i ≤ n+a, halts i) → ∃ d, ∀ l ≥ d, r.ready n a l) :
    (∃ l, r.small n l) ↔ ∀ i ≤ n+a, halts i := by
  constructor
  · rintro ⟨l, p⟩ i hi
    obtain ⟨b, _, h, ready⟩ := (r.discharge n l p).resolve_left quiet
    exact needs b l ready i (hi.trans (Nat.add_le_add_left (least b h) n))
  · intro ok
    obtain ⟨b, hb⟩ := miss
    obtain ⟨t, late⟩ := runs ok
    let d := b + a + t + 1
    by_cases early : ∃ l < d, r.small n l
    · obtain ⟨l, _, p⟩ := early
      exact ⟨l, p⟩
    exact r.finish n a b d hb proof (by omega)
      (fun l _ => ⟨by omega, late l (by omega)⟩) (fun l lt p => early ⟨l, lt, p⟩)
end DelayedProof

namespace Excursion

/-- A reversible process with a strictly rising reading cannot recur. -/
theorem no_repeat_after_rise {β : Type} (step : β → β)
    (inj : Function.Injective step) (state : ℕ → β)
    (next : ∀ i, state (i+1) = step (state i))
    (readout : β → ℕ) (mono : Monotone (fun i => readout (state i)))
    (rise : ∃ i, readout (state i) < readout (state (i+1))) :
    Function.Injective state := by
  have closed : ∀ i j, state i = state j → state (i+1) = state (j+1) := by
    intro i j eq
    rw [next, next, eq]
  have different (i j : ℕ) (lt : i < j) (eq : state i = state j) : False := by
    have back := rewind step inj state next i (j-i) (by rwa [Nat.add_sub_of_le lt.le])
    have frozen := Receipt.cycle state readout closed mono (by omega : 0 < j-i) back
    obtain ⟨k, hk⟩ := rise
    rw [frozen k (Nat.zero_le k), frozen (k+1) (Nat.zero_le _)] at hk
    exact lt_irrefl _ hk
  intro i j eq
  rcases lt_trichotomy i j with lt | same | gt
  · exact (different i j lt eq).elim
  · exact same
  · exact (different j i gt eq.symm).elim
end Excursion

namespace Brocot

/-- Lists have the latest stroke at the head. False replaces the left entry. -/
def pair : List Bool → ℕ × ℕ
  | [] => (1, 1)
  | false::w => ((pair w).1 + (pair w).2, (pair w).2)
  | true::w => ((pair w).1, (pair w).1 + (pair w).2)

def hand (w : List Bool) := (pair w).1 + (pair w).2

theorem valid (w : List Bool) :
    0 < (pair w).1 ∧ 0 < (pair w).2 ∧ Nat.Coprime (pair w).1 (pair w).2 := by
  induction w with
  | nil => decide
  | cons x w ih =>
    cases x
    · simp only [pair, Nat.coprime_add_self_left]
      exact ⟨by omega, ih.2⟩
    · refine ⟨ih.1, ?_, ?_⟩
      · simp only [pair]; omega
      · simp only [pair, Nat.add_comm (pair w).1, Nat.coprime_add_self_right]; exact ih.2.2

theorem recover : Function.Injective pair := by
  intro u v
  induction u generalizing v with
  | nil =>
    cases v with
    | nil => exact fun _ => rfl
    | cons b v =>
      have hv := valid v
      cases b <;> simp only [pair, Prod.mk.injEq] <;> omega
  | cons a u ih =>
    have hu := valid u
    cases v with
    | nil => cases a <;> simp only [pair, Prod.mk.injEq] <;> omega
    | cons b v =>
      have hv := valid v
      cases a <;> cases b <;> simp only [pair, Prod.mk.injEq, List.cons.injEq]
      all_goals first | omega | (intro h; exact ⟨trivial, ih (Prod.ext (by omega) (by omega))⟩)

theorem reach (a b : ℕ) (ha : 0 < a) (hb : 0 < b) (cop : Nat.Coprime a b) :
    ∃ w, pair w = (a,b) := by
  rcases lt_trichotomy a b with h | rfl | h
  · have c : Nat.Coprime a (b-a) := by
      rw [← Nat.coprime_add_self_right, Nat.sub_add_cancel h.le]
      exact cop
    obtain ⟨w, hw⟩ := reach a (b-a) ha (by omega) c
    exact ⟨true::w, by simp [pair, hw]; omega⟩
  · rw [Nat.coprime_self] at cop
    exact ⟨[], by simp [pair, cop]⟩
  · have c : Nat.Coprime (a-b) b := by
      rw [← Nat.coprime_add_self_left, Nat.sub_add_cancel h.le]
      exact cop
    obtain ⟨w, hw⟩ := reach (a-b) b (by omega) hb c
    exact ⟨false::w, by simp [pair, hw]; omega⟩
termination_by a + b

theorem distinguish {u v : List Bool} (same : hand u = hand v)
    (next : hand (false::u) = hand (false::v)) : u = v := by
  simp only [hand, pair] at same next
  exact recover (Prod.ext (by omega) (by omega))

theorem mirror (w : List Bool) : pair (w.map (!·)) = (pair w).swap := by
  induction w with
  | nil => rfl
  | cons x w ih => cases x <;> simp [pair, ih, Nat.add_comm]

def readings : List Bool → List ℕ
  | [] => [2]
  | x :: w => hand (x::w) :: readings w

theorem same_readings (w : List Bool) : readings (w.map (!·)) = readings w := by
  induction w with
  | nil => rfl
  | cons x w ih =>
    have m := mirror (x::w)
    rw [List.map_cons] at m
    simp only [List.map_cons, readings, hand, ih, m, Prod.fst_swap, Prod.snd_swap, Nat.add_comm]

theorem visible {u v : List Bool} (same : readings u = readings v) : hand u = hand v := by
  have h (w : List Bool) : (readings w).head? = some (hand w) := by cases w <;> rfl
  exact Option.some.inj ((h u).symm.trans (same ▸ h v))

theorem nonempty (w : List Bool) : readings w ≠ [] := by cases w <;> simp [readings]

theorem histories (u v : List Bool) :
    readings u = readings v ↔ u = v ∨ u = v.map (!·) := by
  constructor
  · intro same
    have now := visible same
    cases u with
    | nil => cases v <;> simp_all [readings, nonempty]
    | cons x u =>
      cases v with
      | nil => simp [readings, nonempty] at same
      | cons y v =>
        have prev := visible (List.cons.inj same).2
        by_cases eq : x = y
        · left
          apply recover
          subst y
          cases x <;> simp only [hand, pair] at now prev ⊢ <;>
            exact Prod.ext (by omega) (by omega)
        · right
          apply recover
          rw [mirror]
          cases x <;> cases y <;> first | contradiction |
            (simp only [hand, pair, Prod.swap] at now prev ⊢
             exact Prod.ext (by omega) (by omega))
  · rintro (rfl | rfl)
    · rfl
    · exact same_readings _

end Brocot

end MastersTools
