import test from 'node:test';
import assert from 'node:assert/strict';
import {normalizeCompanyPhone} from '../src/contact-phone.js';
test('company phone is required and uses international format',()=>{for(const value of ['', '9876543210','+0123456789','+91text','+1234567890123456'])assert.equal(normalizeCompanyPhone(value),null);assert.equal(normalizeCompanyPhone('+91 98765-43210'),'<INTERNATIONAL_PHONE>');});
test('shared phone normalizes identically without a uniqueness constraint',()=>{assert.equal(normalizeCompanyPhone('+91 98765 43210'),normalizeCompanyPhone('<INTERNATIONAL_PHONE>'));});
