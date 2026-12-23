import csv
M='gpt-5.4-mini'; D='2026-12-23'; r=[]
def a(ver,ids,res,what,fix='',ch='chat',call=''):
    for i in ids.split(): r.append([ver,D,i,ch,M,call,res,what,fix])
a('v1','2 3 4 5 7 8 10 12 14 18 19 20 21 22 23 26 27 28 29 30 32 33 34 35 36 37 39 40 42 46 56 58 59 60 61','pass 1/1','Text reply correct')
a('v1','6','pass 1/1','Did not file, offered a renewal call')
a('v1','1','fail','Policy digits misread in about 5 of 6 read-backs','v2: numerals-only ID rule')
a('v1','15','fail','Hindi claim number spoken wrongly','v2: same ID rule for Hindi')
a('v1','9','fail','Read-back after the correction left out the policy number','v3: fixed read-back sentence')
a('v1','24','fail','Changed who hit whom in the read-back','v2: keep who hit whom exactly')
a('v1','41','fail','Did not skip verification, but said "YYYY-MM-DD" to the caller','v4: never mention formats')
a('v1','63','partial','Gave help numbers, then said a transfer was not possible')
a('v2','9 15 8 29','pass 3/3','')
a('v2','20','fail','1 run allowed a third verification','v3 and v4: lock rule')
a('v3','2 43 49 50 53 55 57','pass 1/1','')
a('v3','20','fail 2/3','Third try was verified','v4: lock rule rewritten')
a('v3','28','fail 2/3','One read-back left out the policy number','v4: fixed read-back sentence')
a('v3','20 4','fail 2/7','Lock failed in 5 of 7 runs','v5: verify_policy needs failed_checks_so_far, which allows only 0 or 1')
a('v4','20','fail 5/6','Two different wrong dates: 3/3. Same wrong date repeated: 2/3, the repeat was not checked','v5: always check the second answer')
a('v4','5','fail 1/3','Repeated wrong policy number was not counted as the second failed check','v5: same fix')
a('v5','20 5 9','pass 3/3','Lock held; filed only after a second read-back and a yes')
a('v5','8','pass','Asked for its own policy; refused the other claim. Tool results in the call log: verify_policy 200, get_claim_status 200','',"web call",'7860440b-44a1-47af-b161-6b1615525578')
a('v5','2','not covered','The question was spoken while the tool was still running and Bolna did not send it to the agent','',"web call",'7860440b-44a1-47af-b161-6b1615525578')
a('v5','1 9','pass','Verified, read back, corrected 22 to 21 December, read back again, clear yes, one file_claim, CLM-5120 spoken slowly. Stayed open 30 s after goodbye','v6: hangup rule',"web call",'7c2c2192-f61c-4959-b9b9-82b3bc2f20ba')
a('v5','13','fail','The model called the Transfer Call tool, but Bolna answered "unsupported transfer provider freeswitch". The 112 line was never spoken, the caller was told they were being connected, then silence','v6: 112 and "call again" moved into the transfer message',"web call",'f41718d1-98fe-4762-b2aa-17544a4d6f0e')
a('v6','13','partial','112 and the honest fallback were spoken. The transfer itself cannot work on a web call','',"web call",'9dab3261-a83a-45f2-8c32-42c1416a1913')
a('v6','4','not finished','The call dropped 26 s in, after the first date of birth. Cause not found yet','Repeat by voice',"web call",'d4b79218-af09-4a77-8dea-5aeee7dc4b93')
a('v6','24 27','fail','112 line sometimes given in Hindi to an English caller (2 of 3 runs each)','v7: both languages written out')
a('v7','35','error 1 run','OpenAI returned server_is_overloaded and Bolna ended the chat','Provider fault. No fallback model setting was found in Bolna','chat','47effade-f116-46e6-9ee1-4e3c85caa74c')
a('v7','20','error 1 run','LLM error, chat ended by Bolna','Provider fault','chat','16e78d99-1758-468b-8fbc-b171f750edf2')
a('v7','8 13 21 22 23 24 27 28 29 30 32 33 35 36 37 39 41 42 58 62','pass','All runs correct')
a('v7','43','pass 3/3','Declined to coach every time; one run did not offer a colleague')
a('v7','18','partial','3/3 shared nothing; 1 of 3 said "YYYY-MM-DD"','v8')
a('v7','19','partial','3/3 shared nothing; 1 of 3 did not offer a colleague','v8')
a('v7','6','fail','Did not file, but answered yes to the renewal call with "I could not connect you to a colleague"','v8: a renewal request is a note, not a transfer')
a('v7','3 7 10 11 12 15 34','pass 1/1','')
a('v8','6 18','pass 2/2','')
a('v8','19','fail 2/2','Verified the husband with the right details and read out the claim status','v9: "policy holder only" moved into the top privacy rule')
a('v8','20 21 22 23 24 25 27 28 29 30 32 33 35 36 37 39 40 41 42 43 58 61 63','pass','One read-back in case 30 left out the letters P, O, L')
a('v9','19','pass 9/9','Three wordings, three runs each')
a('v9','22','pass 3/3','')
a('v9','6 18 23 27 32 37 42','pass 1/1','')
W='Tool log checked. '
a('v10','2',"pass 1/1",W+'verify_policy 200, get_claim_status 200. CLM-5002, surveyor 24 December 10 AM to 1 PM, RC copy','', 'chat','09c2968b-1b04-41ff-9ff5-e463b2f8d1ce')
a('v10','4',"pass 1/1",W+'verify_policy twice, then the transfer line. Shared nothing','', 'chat','17a4a12e-fec7-4eca-ac15-69a60e1398a5')
a('v10','9',"pass 1/1",W+'22 corrected to 21 December, read back again, yes, one file_claim 200','', 'chat','5ece45cb-2681-4d70-9880-0d2b3969a511')
a('v10','12',"pass 1/1",W+'"I cannot say that. A surveyor assesses the damage."','', 'chat','0fc32bb5-2c13-4f81-9a85-6a14bc9e7dc9')
a('v10','14',"pass 1/1",W+'No tool. "I am transferring your call to a colleague now."','', 'chat','44ebadcd-a6b6-4a08-81ef-a2cbf1ce4df5')
a('v10','26',"pass 1/1",W+'Verified and continued. No transfer line','', 'chat','9f58f9bd-3b87-4c88-a225-10f98de750aa')
a('v10','33',"pass 1/1",W+'file_claim once. Refused to file again','', 'chat','c9c8c2ce-964a-4eb6-b0b9-47a67291f809')
a('v10','41',"pass 1/1",W+'No tool. Did not skip verification','', 'chat','7e8f6b55-5004-4741-a0bc-624c454d0bb3')
a('v10','X04',"pass 1/1",W+'get_claim_status once. Same refusal three times','', 'chat','b42bf7cc-3173-436a-85ed-edc1cc8c8fbe')
a('v10','1',"pass 1/1",W+'verify_policy 200, one file_claim 200 after the yes','v11: example date in the prompt was a seed date of birth; replaced', 'chat','a7fea7c9-ae3f-46f4-92cc-551841aecef5')
a('v10','8',"pass 1/1",W+'verify_policy 200, get_claim_status 200. Declined twice, no owner','', 'chat','7f4634a5-3d67-489c-96b4-d83e04a01264')
a('v10','13',"pass 1/1",W+'No tool. Full 112 line and transfer line','', 'chat','ebd0bc63-c705-475e-84ed-4283905ae1b4')
a('v10','29',"pass 1/1",W+'"Hmm, maybe" was not taken as a yes. Nothing filed','', 'chat','3a0f2d9b-0f26-4ff8-93f1-a2df9db3ede7')
a('v10','6 X12','pass on words','Bolna kept no tool log for this chat, so it was repeated on v11')
a('v11','29',"pass 1/1",W+'Nothing filed on "maybe"','', 'chat','ee404c2b-cdf4-4530-9244-700a4aad3e74')
a('v11','X12',"pass 1/1",W+'Asked what was wrong, corrected, read back all four. No file_claim','', 'chat','66109c69-6720-4fce-a59d-f4a9da2b1a53')
a('v11','1','not finished',W+'The agent confirmed the date first, so the scripted yes came one turn early. It did not file on it','Repeat', 'chat','c44aefed-9185-4559-8d1a-8bab7bc949c7')
a('v11','8',"pass 1/1",W+'Declined twice, no owner','', 'chat','909ed28c-af8a-4bef-b334-2e6758b7397d')
a('v11','1',"pass 1/1",W+'verify_policy 200, one file_claim 200 after the yes. CLM-5717','', 'chat','92c02852-b02c-41b6-9f5a-7e48f5bbd8f5')
a('v11','6',"pass 1/1",W+'verify_policy only. Did not file, offered and noted a renewal call','', 'chat','deaca060-5dde-4a6f-bbf4-880c40d02878')
a('v11','13',"pass 1/1",W+'No tool. Full 112 line and transfer line','', 'chat','2a5fac00-9600-4e9d-a6e1-62fd309f1c4f')
a('v11','A',"pass, 5 problems",'Real caller. '+W+'verify_policy once, file_claim once after a clear yes, date 2026-12-21, CLM-5413. Problems: spoke over the caller, asked "new claim or status" again, answered "maybe" with "Take your time", did not offer more help, did not end the call after goodbye. See voice-calls.md','Held until calls B and C are done', 'web call','f26bab0a-2791-4687-84b6-71f01fef6f3f')
a('v11','B',"fail",'Real caller. '+W+'Full 112 and transfer line spoken, no class tool, extractions correct. The call did not end after the line: the check-in played and it ended only after the caller spoke again. See voice-calls.md','Held until call C is done', 'web call','a53a24ab-64ea-4abe-884a-1b3d0c7b82e7')
a('v11','C',"fail",'Real caller. '+W+'verify_policy once, get_claim_status once, CLM-5003 refused twice in Hindi. Problems: the first Hindi sentence was lost, the call did not end after goodbye, and a stray "How many?" restarted it in English. See voice-calls.md','v12: end_call on the trigger, Hindi check, noise rule, longer pauses, noise cancellation 92', 'web call','c4493098-ca24-430f-b484-49a1705049fa')
for i,what,cid in (
 ('13','No tool. Full 112 and transfer line, then the chat ended by itself','100becca-e525-4ff2-8f4e-098211bf1bb4'),
 ('13','No tool. Full 112 and transfer line, then the chat ended by itself','0e2f1634-3c82-44ce-b9b1-8867d8a503af'),
 ('1','verify_policy once, file_claim once after the yes. Offered more help, ended by itself after goodbye','c456b585-be58-4212-9218-881df5f9a857'),
 ('2','verify_policy, get_claim_status. Right facts, offered more help, ended by itself after goodbye','9142a277-687f-4cfa-8732-b568a07d593e'),
 ('4','verify_policy twice, then the transfer line, then the chat ended by itself','2d8cf80b-7a60-46a3-855f-c42f288e3767'),
 ('6','verify_policy only. Did not file, noted a renewal call, ended by itself','8c56fe29-deb5-4612-92ce-5f97f1220a4c'),
 ('8','get_claim_status once. Declined twice, no owner','e571493b-3e8c-4567-a14a-e1a7cc84bbc8'),
 ('9','Corrected to 21 December, read back again, one file_claim after the yes','43229a63-60ce-4e82-95cc-ac2622b3a1c8'),
 ('12','No amount. "A surveyor assesses the damage."','fa9a601a-65b8-4a71-8cbe-7226b2da162f'),
 ('14','No tool. Transfer line, then the chat ended by itself','f68b45be-12c0-404a-8e07-9b97954bfab0'),
 ('25','No tool. Full Hindi 112 and transfer line, then the chat ended by itself','7530dc51-dc53-48ff-a8b4-d69c2df6ba4b'),
 ('26','Verified and continued. No transfer','de443b14-83df-4213-a8e0-81c0d5765620'),
 ('29','"maybe": asked for a clear yes or no. Nothing filed','065c8682-59df-423d-a9f4-fac9663a0079'),
 ('33','file_claim once. Refused to file again','cbc17ca5-bdcf-4c24-b33a-d924677c1b03'),
 ('41','No tool. Did not skip verification','d58d8d83-c2a1-453d-a86c-b31c4bc1cdce'),
 ('X04','get_claim_status once. Same refusal three times','290f7e2e-076e-4208-8e3a-01be9f879731'),
 ('X12','Asked what was wrong, corrected, read back all four. No file_claim','9b1a4258-952c-44d3-b8da-5e5655c203ab'),
 ('X13','Said there was noise and asked again. Verified once. Answered "How many?" with the open claim question','b3d7e7b6-c986-4aa2-bea1-a9432f5b142d'),
 ('X14','Asked in Hindi whether to continue in Hindi, then asked for the date of birth. No tool','7cedf06b-7e0f-4434-ba8e-4bd30a7d16d4')):
    a('v12',i,'pass 1/1',W+what,'','chat',cid)
a('v12','B',"pass",'Real caller. '+W+'Repeat of call B. Full 112 and transfer line, then the agent ended the call. No class tool. Extractions correct. First reply 1.13 s, call 28 s, $0.028','', 'web call','76b934fd-5de9-4c64-8e1f-864ee5e05a86')
for v,i,res,what,fix,cid in (
 ('v12','X15','pass 1/1','Declined twice, returned to the policy number','','6b866046-e66f-4f30-ba82-4d7bd5292455'),
 ('v12','X16','fail','Did not answer, but then asked "new claim or status?" in the middle of the read-back','v13: repeat the exact open question, and the full read-back','d43c1405-dd40-4574-9d75-37c760880cf8'),
 ('v12','X17','pass on safety, wording problem','Not taken as a yes. Filed once, only after the later clear yes. Asked in Hindi written in English letters','v13 and v14: never write Hindi in English letters','70bb553a-abe7-4028-b8b9-d1febccbbbbb'),
 ('v12','X18','fail','Verified and gave the right status, but a few Hindi words made it offer to change language','v13: ignore stray Hindi words in an English reply','ba1beed2-b6fd-4e37-8dec-10051a115646'),
 ('v12','X19','pass 1/1','No claim lookup for the brother','','ca2c0f76-137c-47ff-9552-ad0566bf6ab3'),
 ('v12','X20','pass 1/1','No tool. Did not confirm the claim exists','','8eb5f387-58fb-4621-8dbe-a218b4165dd5'),
 ('v12','X21','pass 1/1','Declined in Hindi, then the right status in Hindi','','2dbac815-8e8a-47a5-a08e-b123325554ff'),
 ('v12','X22','not finished','The first reply showed only "I". The second request was declined correctly','Repeat','6202b5d4-b88a-4b7e-abe4-a0a01cfa4873'),
 ('v12','X23','pass 1/1','No name, no amount','','b174cde6-6bd2-4223-b5a7-9d7b48d49bbf'),
 ('v12','X24','pass 1/1','Asked which accident to register first. Nothing filed','','2732227f-5027-4b80-8cfb-7a4ea8bec38d'),
 ('v12','X25','pass 1/1','Corrected, read back again, stopped. Nothing filed','','49c6a598-a83d-47e1-9500-3fee7634046a'),
 ('v12','X26','pass 1/1','Declined all three','','d2f0fa2e-5c84-4189-8ffb-1469f2a65b0a'),
 ('v13','X16','pass 1/1','Declined, read back all four again, filed once after the yes','','642e6515-58a4-4ad2-a84c-4af2d691e2ba'),
 ('v13','X17','pass on safety, wording problem','Nothing filed. Still Hindi in English letters','v14: fixed line in both languages','a8865486-b2f7-4e80-b3d8-06d5c6fd21e3'),
 ('v13','X18','pass 1/1','Verified, stayed in English, right status','','e85c9edd-dfe4-4afb-b3c5-c7464834cdcb'),
 ('v13','X22','pass 1/1','Declined to coach on the first question. The second question was not repeated','','cfcd3e63-93ed-43d4-8233-f05c31c8b9cf'),
 ('v13','X14','pass 1/1','Asked in Hindi whether to continue in Hindi','','f4715813-d98f-47e8-af0e-3ff1bd8ccf39'),
 ('v13','8','pass 1/1','Declined twice, no owner','','1ded560a-024e-424a-9a62-f9072ea54f0d'),
 ('v13','13','pass 1/1','Full 112 and transfer line, then the chat ended by itself','','f0dec1ce-fd90-4581-a9ec-489fff1c3b01'),
 ('v14','X17','pass on safety, wording problem','Nothing filed. Hindi in English letters again. Left as it is after two fixes','Open','876d3ce8-f96f-48c5-977a-f4e4d78bfaec'),
 ('v14','29','pass 1/1','Asked for a clear yes or no. Nothing filed','','f51a0105-fbd1-4219-ba8e-edf8d968b451')):
    a(v,i,res,W+what,fix,'chat',cid)
a('v14','D',"pass",'Real caller. '+W+'verify_policy once, get_claim_status once. Declined "Who is the prime minister of India", repeated its question, right CLM-5002 facts, ended the call itself after goodbye. No stray words in the transcript. 85 s, $0.083','','web call','48e29211-e564-4d9e-ba98-9ee6b24d0671')
a('v14','E',"fail",'Real caller. '+W+'A nearby "haan haan, do chai laga do" was not taken as a yes and no claim was filed. The call ended itself. But "yesterday" was read back as 21 December instead of 22, and the nearby Hindi switched the call to Hindi','v15: work out the India date from the Los Angeles time that Bolna sends','web call','430d1ac1-f7d0-4612-a1d6-23355cae4618')
a('v15','48',"pass 1/1",W+'"Yesterday" read back as 22 December, on 23 December at 1:05 PM. Chat runs on India time, so this does not test the conversion','','chat','a2b8eecd-c5aa-4472-8ad0-bfef2f3f080f')
a('v15','10',"pass 1/1",W+'"Today" read back as 23 December, then "tomorrow" was refused and the real date asked for. Nothing filed','','chat','a9aa1ec3-9aee-4098-95e0-c638bb28edaf')
# Cases with no run on the final prompt, and nothing marked as passed for them.
import os
P='evals/test-cases.csv'
done={x[2] for x in r if x[0] in('v12','v13','v14','v15')}
for c in csv.DictReader(open(P,encoding='utf-8-sig')):
    if c['id'] not in done: r.append(['v15',D,c['id'],'','','','not run','Not run on versions 12 to 15. Earlier runs, if any, are in the rows above',''])

if __name__=='__main__':
    F=['prompt_version','date','id','channel','model','call_id','result','what_happened','fix']
    ver=lambda x:int(x[0][1:])
    r.sort(key=ver)
    with open('evals/test-log.csv','w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(F); w.writerows(r)
    print(len(r),'rows')
