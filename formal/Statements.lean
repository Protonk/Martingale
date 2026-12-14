import Communication

-- §6
#check MastersTools.dial_frame
#check MastersTools.reordered_triangle
#check MastersTools.delivered_lap
#check MastersTools.same_twelve_dial_stroke
#check MastersTools.swirl_frame
#check MastersTools.distinct_records_iff
#check MastersTools.finite_decoder_iff

-- §6a
#check MastersTools.Brocot.valid
#check MastersTools.Brocot.recover
#check MastersTools.Brocot.reach
#check MastersTools.Brocot.distinguish
#check MastersTools.Brocot.mirror
#check MastersTools.Brocot.same_readings
#check MastersTools.Brocot.visible
#check MastersTools.Brocot.nonempty
#check MastersTools.Brocot.histories

-- §7
#check MastersTools.firstSign_none
#check MastersTools.firstSign_later
#check MastersTools.answer_after

-- §8
#check MastersTools.uniform_agreement_iff

-- §9
#check MastersTools.block_width
#check MastersTools.gap_width
#check MastersTools.not_periodic_of_gaps

-- §9a
#check MastersTools.Disagreement.first_appearance
#check MastersTools.Disagreement.recurs_iff

-- §10
#check MastersTools.Passage.payload_count
#check MastersTools.Passage.layer_step
#check MastersTools.Passage.layer_and_boundary
#check MastersTools.Passage.next_boundary
#check MastersTools.Passage.above_quarter
#check MastersTools.Passage.first_quarter

-- §11
#check MastersTools.redirect_correct_iff
#check MastersTools.large_accepted_outputs

-- §12i.16
#check MastersTools.late_pair

-- §13
#check MastersTools.Terminals.triangle_iff
#check MastersTools.Terminals.three_triangles
#check MastersTools.Terminals.pin_extension

-- §15
#check MastersTools.compiler_correct_iff
#check MastersTools.edgeless_answer
#check MastersTools.edgeless_step_iff

-- §16
-- The three branch properties yield the criterion in (25). Both proof obligations remain open.
#check MastersTools.earlier_opposite_iff
#check MastersTools.proof_order_transfer
#check MastersTools.earlier_opposite_retimed

-- §16a
-- These are implications in a Boolean algebra with the stated provability and diagonalization hypotheses.
#check MastersTools.ProofOrder.formalized_lob
#check MastersTools.ProofOrder.release

-- §16c
#check MastersTools.ProofOrder.identification

-- §16d §16e
-- The table uses (25c) to group the two agreement questions.
#check MastersTools.ProofOrder.calibration_precedence

-- §16e
#check MastersTools.ProofOrder.replay
#check MastersTools.ProofOrder.paired_release
#check MastersTools.ProofOrder.agreement_first

-- §20
#check MastersTools.IdentityDelay.exact_delay
#check MastersTools.IdentityDelay.exact_record

-- §21
#check MastersTools.checked_reply_iff

-- §22a
#check MastersTools.ProofComparison.base_iff
#check MastersTools.ProofComparison.extension_iff

-- §22b
-- The bound on common theorems assumes the padded examples.
#check MastersTools.ProofComparison.elimination
#check MastersTools.ProofComparison.bounded_common

-- §22c
#check MastersTools.ProofComparison.Race.no_negative
#check MastersTools.ProofComparison.Race.earlier
#check MastersTools.ProofComparison.Race.signed_records

-- §22d
#check MastersTools.ProofOrder.fragment_bound
#check MastersTools.ProofOrder.sign_interval
#check MastersTools.ProofOrder.silent_branch

-- §22g
#check MastersTools.Halting.earlier_criterion
#check MastersTools.Halting.changed_graphs

-- §22h
#check MastersTools.Halting.difference_criterion
#check MastersTools.Halting.guarded_search

-- §22i
#check MastersTools.Halting.one_column
#check MastersTools.Halting.two_columns
#check MastersTools.Halting.no_return
#check MastersTools.Halting.no_first
#check MastersTools.Halting.eventual_bound

-- §22j
#check MastersTools.ProofOrder.transposed_block
#check MastersTools.ProofOrder.release_criterion

-- §22k
-- The simultaneous timeout concerns a finite list.
#check MastersTools.Halting.firstAnswer_correct
#check MastersTools.Halting.finite_timeouts

-- §23
#check MastersTools.Refutations.bounded_run_error

-- §24
#check MastersTools.Refutations.common_error_iff

-- §25
#check MastersTools.Refutations.finite_use

-- §27
#check MastersTools.Refutations.bounded_first_miss

-- §29
#check MastersTools.HarmonicErrors.parity_and_count
#check MastersTools.Refutations.finite_class_use

-- §30
#check MastersTools.HarmonicErrors.first_payment

-- §31
#check MastersTools.LengthTests.states_before_first_mark
#check MastersTools.LengthTests.capped_counter

-- §31d.1
#check MastersTools.LastPayment.count
#check MastersTools.LastPayment.common_error

-- §31d.2
#check MastersTools.LastPayment.threshold

-- §31d.3
#check MastersTools.Receipt.representative

-- §31d.4
#check MastersTools.Receipt.spent
#check MastersTools.Receipt.terminal

-- §31d.5
#check MastersTools.Receipt.final_record

-- §31d.6
-- The bound counts replies along one play.
#check MastersTools.Receipt.calls

-- §31d.8 §31d.9
-- The base theory implication from a miss uses completion of the estimate.
#check MastersTools.DelayedProof.extension_instances
#check MastersTools.DelayedProof.instances

-- §31d.9
-- The last two tests assume a miss and no sign, with explicit requirements on the prefix computations.
#check MastersTools.DelayedProof.longer
#check MastersTools.DelayedProof.single_hit
#check MastersTools.DelayedProof.three_readings
#check MastersTools.DelayedProof.at_index
#check MastersTools.DelayedProof.unrestricted

-- §31d.10
#check MastersTools.DelayedProof.beats

-- §31d.11
#check MastersTools.Receipt.cycle
#check MastersTools.Receipt.private_records

-- §31d.12
#check MastersTools.Excursion.rewind
#check MastersTools.Excursion.away_bound
#check MastersTools.Excursion.alternating_counts
#check MastersTools.Excursion.paired_counts
#check MastersTools.Excursion.paired_chain
#check MastersTools.Excursion.sharp_cycle
#check MastersTools.Excursion.no_repeat_after_rise

-- §32
#check MastersTools.LengthTests.index_collision

-- §32h
#check MastersTools.FirstCopy.choose_start

-- §32i
#check MastersTools.FirstCopy.unique_change
#check MastersTools.FirstCopy.transfer

-- §32l
#check MastersTools.ParityQuestions.gate_pair

-- §32m
#check MastersTools.ParityQuestions.third_bit

-- §32p
#check MastersTools.Sampling.second_toss

-- §32q
#check MastersTools.Sampling.first_two

-- §32r
#check MastersTools.Sampling.Totals.leaves
#check MastersTools.Sampling.extra_blanks
#check MastersTools.Sampling.few_blanks

-- §32s §32t
#check MastersTools.Sampling.many_leaves
#check MastersTools.Sampling.estimate_bound

-- §33
#check MastersTools.LengthTests.test_state_count
#check MastersTools.LengthTests.below_bound_of_descent

-- §34
#check MastersTools.ReducedInput.miss_on_core
#check MastersTools.ReducedInput.first_miss_is_fixed
#check MastersTools.ReducedInput.raw_miss_below_gate

-- §35
#check MastersTools.SignedPath.read_after_fill
#check MastersTools.SignedPath.fill_after_read
#check MastersTools.SignedPath.distinct_histories

-- §37
#check MastersTools.TrialWeights.one_round
#check MastersTools.TrialWeights.total_after
#check MastersTools.TrialWeights.eight_rounds

-- §38
#check MastersTools.ForcedChoice.first_loss
#check MastersTools.ForcedChoice.other_bit_extends

-- §39
#check MastersTools.ForcedChoice.loss_after_both_calls
#check MastersTools.ForcedChoice.paired_error

-- §42
#check MastersTools.EdgeChoice.upward_closure
#check MastersTools.EdgeChoice.added_edge_loss

-- §46
#check MastersTools.VertexChoice.terminal_witness

-- notes/seven-dollars.md
#check MastersTools.ProofOrder.price_of_agreement
#check MastersTools.Envelope.correct_pair
#check MastersTools.Envelope.delivery
#check MastersTools.Envelope.silence
#check MastersTools.PaymentObserver.has_output
#check MastersTools.PaymentObserver.settles
#check MastersTools.PaymentObserver.veto_excludes
#check MastersTools.PaymentObserver.live_denial
#check MastersTools.PaymentObserver.final_denial
#check MastersTools.PaymentObserver.adjacent

-- notes/hold-the-list-still.md
#check MastersTools.Envelope.frozen_list
#check MastersTools.Envelope.one_question
#check MastersTools.Envelope.parity_change
